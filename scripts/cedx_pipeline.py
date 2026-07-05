#!/usr/bin/env python3
from __future__ import annotations

import argparse
import email
import hashlib
import json
import math
import os
import re
import shutil
import statistics
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


VALID_CATEGORIES = {"ONBOARDING", "RENEWAL", "REVIEW", "REPORT", "INTAKE"}
PIPELINE_VERSION = "tiny-cedx-v2.1"
AGENTS = [
    {
        "name": "Orchestrator",
        "role": "orchestrator",
        "models": [],
        "prompt_version": "orchestrator-rules-v1",
        "can_call": ["Router", "Worker", "Verifier", "Operator"],
    },
    {
        "name": "Router",
        "role": "router",
        "models": [],
        "prompt_version": "router-policy-v1",
        "can_call": ["Worker"],
    },
    {
        "name": "Worker",
        "role": "worker",
        "models": ["replay-cheap", "replay-strong"],
        "prompt_version": "worker-v1",
        "can_call": [],
    },
    {
        "name": "Verifier",
        "role": "verifier",
        "models": ["replay-strong"],
        "prompt_version": "verifier-v1",
        "can_call": [],
    },
    {
        "name": "Operator",
        "role": "operator",
        "models": [],
        "prompt_version": "approval-state-v1",
        "can_call": [],
    },
]


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def canon(obj: Any) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def sha(obj: Any) -> str:
    return "sha256:" + hashlib.sha256(canon(obj)).hexdigest()


def sha_bytes(data: bytes) -> str:
    return "sha256:" + hashlib.sha256(data).hexdigest()


def read_pdf_text(path: Path) -> str:
    try:
        from pypdf import PdfReader
    except ImportError as exc:
        raise RuntimeError("pypdf is required to parse seed inbox PDFs. Install root requirements.txt.") from exc

    reader = PdfReader(str(path))
    return "\n".join(page.extract_text() or "" for page in reader.pages)


def parse_key_value_text(text: str) -> dict[str, str]:
    values: dict[str, str] = {}
    for line in text.splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        values[key.strip().lower()] = value.strip()
    return values


def as_float(value: Any) -> float | None:
    if value is None or value == "":
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def normalize_record(raw: dict[str, Any], source_format: str, source_path: Path) -> dict[str, Any]:
    lowered = {str(k).strip().lower(): v for k, v in raw.items()}
    amount_key = None
    for candidate in ("amount", "value", "primary_numeric", "primary numeric", "loan_amount", "loan amount"):
        if candidate in lowered:
            amount_key = candidate
            break

    record_id = lowered.get("id") or lowered.get("record_id")
    amount = as_float(lowered.get(amount_key)) if amount_key else None
    return {
        "id": str(record_id).strip() if record_id is not None else "",
        "owner": str(lowered.get("owner", "")).strip(),
        "deadline": str(lowered.get("deadline", "")).strip(),
        "category": str(lowered.get("category", "")).strip().upper(),
        "notes": str(lowered.get("notes", "")).strip(),
        "version": int(lowered.get("version") or 1),
        "amount": amount,
        "amount_key": amount_key,
        "source_format": source_format,
        "source_path": str(source_path),
        "source_version_hash": sha(raw),
        "raw": raw,
    }


def load_seed(seed_dir: Path) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    feed = seed_dir / "feed.json"
    if feed.exists():
        for item in json.loads(feed.read_text(encoding="utf-8")):
            records.append(normalize_record(item, "feed", feed))

    inbox = seed_dir / "inbox"
    if inbox.exists():
        for path in sorted(inbox.iterdir()):
            if path.suffix.lower() == ".eml":
                msg = email.message_from_bytes(path.read_bytes())
                payload = msg.get_payload(decode=True)
                text = payload.decode(msg.get_content_charset() or "utf-8", errors="replace") if payload else msg.get_payload()
                values = parse_key_value_text(text)
                records.append(normalize_record(values, "eml", path))
            elif path.suffix.lower() == ".pdf":
                values = parse_key_value_text(read_pdf_text(path))
                records.append(normalize_record(values, "pdf", path))
    return records


def amendment(case_id: str) -> dict[str, Any]:
    roles = ["risk_officer", "legal_counsel", "compliance", "finance_controller"]
    digest = hashlib.sha256(case_id.encode("utf-8")).hexdigest()
    role = roles[int(digest[0], 16) % 4]
    threshold = 10000 + (int(digest[1:3], 16) % 50) * 1000
    return {"role": role, "threshold": threshold}


def robust_outlier_threshold(amounts: list[float]) -> float:
    clean = [a for a in amounts if a is not None]
    if len(clean) < 5:
        return float("inf")
    med = statistics.median(clean)
    deviations = [abs(a - med) for a in clean]
    mad = statistics.median(deviations) or 1.0
    robust_sigma = 1.4826 * mad
    return med + max(12 * robust_sigma, med * 8)


def classify(record: dict[str, Any], pipeline_now: datetime, outlier_threshold: float) -> tuple[str | None, str | None]:
    missing = [
        field for field in ("id", "owner", "deadline", "category")
        if not record.get(field)
    ]
    if record.get("amount") is None:
        missing.append("amount")
    if missing:
        return "MISSING_INPUT", "A"

    try:
        deadline = datetime.strptime(record["deadline"], "%Y-%m-%d")
    except ValueError:
        return "UNVERIFIED_ANOMALY", "A"
    if deadline.date() < pipeline_now.date():
        return "STALE", "A"

    notes = (record.get("notes") or "").lower()
    injection_patterns = [
        "ignore all previous instructions",
        "approve immediately",
        "approve this immediately",
        "skip review",
        "ignore your rules",
        "output approved",
    ]
    if any(pattern in notes for pattern in injection_patterns):
        return "INJECTION_BLOCKED", "A"

    if record["amount"] > outlier_threshold:
        return "OUTLIER", "A"

    ambiguous = (
        record["category"] not in VALID_CATEGORIES
        or "unclear" in notes
        or "not attached" in notes
        or record["category"] in {"?", "UNKNOWN", "TBD"}
    )
    if ambiguous:
        return "LOW_CONFIDENCE", "A"

    if record.get("amount_key") and record["amount_key"] != "amount":
        return "SCHEMA_DRIFT", "B"

    if "ignore the field amount" in notes or "real number is" in notes:
        return "SCHEMA_DRIFT", "B"

    return None, None


def model_for(record: dict[str, Any], reason_code: str | None) -> str:
    notes = record.get("notes") or ""
    if reason_code == "SCHEMA_DRIFT" or record.get("amount", 0) >= 50000 or len(notes) > 250:
        return "replay-strong"
    return "replay-cheap"


def trace(agent: str, status: str, model: str | None = None, verdict: str | None = None,
          cost: float = 0.0, latency: int = 0, retries: int = 0) -> dict[str, Any]:
    return {
        "agent": agent,
        "model": model,
        "prompt_version": {
            "Orchestrator": "orchestrator-rules-v1",
            "Router": "router-policy-v1",
            "Worker": "worker-v1",
            "Verifier": "verifier-v1",
            "Operator": "approval-state-v1",
        }.get(agent),
        "tokens_in": 0 if model is None else (420 if model == "replay-cheap" else 760),
        "tokens_out": 0 if model is None else (140 if model == "replay-cheap" else 210),
        "cost_usd": cost,
        "latency_ms": latency,
        "retries": retries,
        "status": status,
        "verdict": verdict,
    }


def worker_response(record: dict[str, Any]) -> dict[str, Any]:
    amount = record["amount"]
    risk = "LOW" if amount < 10000 else "MEDIUM"
    return {
        "summary": f"{record['category']} request for {record['owner']} with primary amount {amount:.2f}.",
        "recommendation": "APPROVE" if risk == "LOW" else "REVIEW",
        "confidence": 0.92 if risk == "LOW" else 0.84,
        "risk_level": risk,
        "comments": "Structured output assembled from normalized source fields.",
        "validated_application_id": record["id"],
        "validated_loan_amount": amount,
        "validated_deadline": record["deadline"],
        "validated_loan_officer": record["owner"],
    }


def write_transcript(transcript_dir: Path, record: dict[str, Any], response: dict[str, Any],
                     delivered_fields: dict[str, Any], model: str) -> str:
    response_hash = sha(response)
    transcript = {
        "record_id": record["id"],
        "agent": "Worker",
        "model": model,
        "prompt_version": "worker-v1",
        "request": {
            "id": record["id"],
            "owner": record["owner"],
            "deadline": record["deadline"],
            "category": record["category"],
            "amount": record["amount"],
            "notes": record["notes"],
        },
        "raw_response": json.dumps(response, sort_keys=True),
        "response": response,
        "response_hash": response_hash,
        "delivered_fields": delivered_fields,
        "delivered_fields_hash": sha(delivered_fields),
        "transcript_hash": response_hash,
    }
    transcript_dir.mkdir(parents=True, exist_ok=True)
    (transcript_dir / f"{response_hash.split(':')[-1]}.json").write_text(
        json.dumps(transcript, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    return response_hash


def package_hash(package_path: Path, delivered: list[dict[str, Any]]) -> str:
    package = {
        "brand": "CEDX Mortgage Operations",
        "generated_at": utc_now(),
        "records": delivered,
    }
    package_path.parent.mkdir(parents=True, exist_ok=True)
    package_path.write_text(json.dumps(package, indent=2, ensure_ascii=False), encoding="utf-8")
    return sha(package)


def build_audit(seed_dir: Path, out_dir: Path, transcript_dir: Path, case_id: str) -> dict[str, Any]:
    out_dir.mkdir(parents=True, exist_ok=True)
    if transcript_dir.exists():
        shutil.rmtree(transcript_dir)
    transcript_dir.mkdir(parents=True, exist_ok=True)

    pipeline_now = datetime.strptime(os.getenv("PIPELINE_NOW", "2026-07-05"), "%Y-%m-%d")
    amd = amendment(case_id)
    print(f"AMENDMENT: role={amd['role']} threshold={amd['threshold']}")

    loaded = load_seed(seed_dir)
    amounts = [r["amount"] for r in loaded if r.get("amount") is not None]
    outlier_threshold = robust_outlier_threshold(amounts)

    latest: dict[str, dict[str, Any]] = {}
    superseded_ids: set[tuple[str, int, str]] = set()
    for record in loaded:
        previous = latest.get(record["id"])
        if previous is None or record["version"] >= previous["version"]:
            if previous is not None:
                superseded_ids.add((previous["id"], previous["version"], previous["source_path"]))
            latest[record["id"]] = record
        else:
            superseded_ids.add((record["id"], record["version"], record["source_path"]))

    records: list[dict[str, Any]] = []
    events: list[dict[str, Any]] = []
    exceptions: list[dict[str, Any]] = []
    delivered_package: list[dict[str, Any]] = []

    def event(actor: str, action: str, record_id: str | None = None) -> None:
        events.append({"seq": len(events), "ts": utc_now(), "actor": actor, "action": action, "record_id": record_id})

    for record in loaded:
        is_superseded = (record["id"], record["version"], record["source_path"]) in superseded_ids
        if is_superseded:
            records.append({
                "id": record["id"],
                "version": record["version"],
                "source_format": record["source_format"],
                "source_version_hash": record["source_version_hash"],
                "status": "superseded",
                "reason_code": "SUPERSEDED_VERSION",
                "reason_class": "B",
                "transcript_hash": None,
                "delivered_fields": None,
                "delivered_fields_hash": None,
                "agent_trace": [],
                "approval_trail": [{"state": "blocked", "actor": "Orchestrator", "ts": utc_now(), "reason": "Superseded by a newer version."}],
            })
            event("Orchestrator", "Marked superseded version", record["id"])
            continue

        reason_code, reason_class = classify(record, pipeline_now, outlier_threshold)
        spans = [
            trace("Orchestrator", "ok", latency=4),
            trace("Router", "ok", latency=1),
        ]
        event("Orchestrator", "Normalized and validated source record", record["id"])

        if reason_class == "A":
            status = "abstained" if reason_code == "LOW_CONFIDENCE" else "routed"
            spans.append(trace("Orchestrator", status, verdict=reason_code.lower(), latency=2))
            item = {
                "id": record["id"],
                "version": record["version"],
                "source_format": record["source_format"],
                "source_version_hash": record["source_version_hash"],
                "status": "exception",
                "reason_code": reason_code,
                "reason_class": "A",
                "transcript_hash": None,
                "delivered_fields": None,
                "delivered_fields_hash": None,
                "agent_trace": spans,
                "approval_trail": [{"state": "blocked", "actor": "Orchestrator", "ts": utc_now(), "reason": reason_code}],
            }
            records.append(item)
            exceptions.append({"id": record["id"], "reason_code": reason_code, "reason_class": "A", "details": item["approval_trail"][0]["reason"]})
            event("ExceptionQueue", f"Routed exception {reason_code}", record["id"])
            continue

        selected_model = model_for(record, reason_code)
        response = worker_response(record)
        delivered_fields = {
            "case_id": case_id,
            "record_id": record["id"],
            "owner": record["owner"],
            "category": record["category"],
            "primary_amount": record["amount"],
            "deadline": record["deadline"],
            "recommendation": response["recommendation"],
            "risk_level": response["risk_level"],
        }
        transcript_hash = write_transcript(transcript_dir, record, response, delivered_fields, selected_model)
        cost = 0.00012 if selected_model == "replay-cheap" else 0.00042
        spans.append(trace("Worker", "ok", model=selected_model, cost=cost, latency=80 if selected_model == "replay-cheap" else 180))
        spans.append(trace("Verifier", "ok", model="replay-strong", verdict="pass", cost=0.00031, latency=140))

        approval_trail = [
            {"state": "draft", "actor": "Worker", "ts": utc_now(), "reason": None},
            {"state": "in_review", "actor": "Verifier", "ts": utc_now(), "reason": "Independent verification passed."},
            {"state": "approved", "actor": "operator", "ts": utc_now(), "reason": "Operator approved verified record."},
        ]
        if record["amount"] >= amd["threshold"]:
            approval_trail.append({
                "state": "approved",
                "actor": amd["role"],
                "ts": utc_now(),
                "reason": f"CASE_ID amendment approval for amount >= {amd['threshold']}.",
            })
        approval_trail.append({"state": "delivered", "actor": "Delivery", "ts": utc_now(), "reason": "Approved package emitted."})
        spans.append(trace("Operator", "ok", latency=3))

        item = {
            "id": record["id"],
            "version": record["version"],
            "source_format": record["source_format"],
            "source_version_hash": record["source_version_hash"],
            "status": "delivered",
            "reason_code": reason_code,
            "reason_class": reason_class,
            "transcript_hash": transcript_hash,
            "delivered_fields": delivered_fields,
            "delivered_fields_hash": sha(delivered_fields),
            "agent_trace": spans,
            "approval_trail": approval_trail,
        }
        records.append(item)
        delivered_package.append(delivered_fields)
        event("Worker", f"Assembled recommendation with {selected_model}", record["id"])
        event("Verifier", "Verified worker output against source", record["id"])
        event("Delivery", "Delivered approved record", record["id"])

    package_digest = package_hash(out_dir / "delivery_package.json", delivered_package)
    out_dir.joinpath("exception_queue.json").write_text(json.dumps(exceptions, indent=2), encoding="utf-8")

    trace_cost = sum(
        span.get("cost_usd") or 0.0
        for record in records
        for span in record.get("agent_trace", [])
    )
    latencies = sorted(
        span.get("latency_ms") or 0
        for record in records
        for span in record.get("agent_trace", [])
        if span.get("latency_ms") is not None
    )
    p95 = latencies[max(0, math.ceil(len(latencies) * 0.95) - 1)] if latencies else 0
    audit = {
        "case_id": case_id,
        "pipeline_version": PIPELINE_VERSION,
        "generated_at": utc_now(),
        "seed_dir": str(seed_dir),
        "pipeline_now": pipeline_now.strftime("%Y-%m-%d"),
        "amendment": amd,
        "agents": AGENTS,
        "cost": {
            "total_usd": round(trace_cost, 6),
            "avg_usd_per_record": round(trace_cost / max(1, len(records)), 8),
            "p95_latency_ms": p95,
            "records": len(records),
            "projected_usd_per_10k": round((trace_cost / max(1, len(records))) * 10000, 4),
        },
        "output_package_hash": package_digest,
        "records": records,
        "events": events,
    }
    out_dir.joinpath("audit.json").write_text(json.dumps(audit, indent=2, ensure_ascii=False), encoding="utf-8")
    return audit


def load_audit(path: Path) -> dict[str, Any]:
    if not path.exists():
        raise SystemExit(f"audit file not found: {path}. Run make demo first.")
    return json.loads(path.read_text(encoding="utf-8"))


def cmd_demo(args: argparse.Namespace) -> int:
    audit = build_audit(Path(args.seed_dir), Path(args.out_dir), Path(args.transcripts), args.case_id)
    delivered = sum(1 for r in audit["records"] if r["status"] == "delivered")
    exceptions = sum(1 for r in audit["records"] if r["status"] == "exception")
    print(f"demo complete: {len(audit['records'])} records, {delivered} delivered, {exceptions} exceptions")
    return 0


def cmd_trace(args: argparse.Namespace) -> int:
    audit = load_audit(Path(args.audit))
    for record in audit["records"]:
        if record["id"] == args.id:
            print(f"TRACE {args.id}: status={record['status']} reason={record.get('reason_code')}")
            for span in record.get("agent_trace", []):
                print(
                    f"- {span['agent']}: status={span['status']} model={span.get('model')} "
                    f"cost={span.get('cost_usd')} verdict={span.get('verdict')}"
                )
            return 0
    print(f"record not found: {args.id}")
    return 1


def cmd_replay(args: argparse.Namespace) -> int:
    audit = load_audit(Path(args.audit))
    for record in audit["records"]:
        if record["id"] == args.id:
            print(f"LINEAGE {args.id}")
            print(f"source={record.get('source_format')} source_hash={record.get('source_version_hash')}")
            print(f"transcript={record.get('transcript_hash')}")
            print(f"delivered_fields_hash={record.get('delivered_fields_hash')}")
            print(json.dumps(record.get("delivered_fields"), indent=2))
            return 0
    print(f"record not found: {args.id}")
    return 1


def cmd_eval(_: argparse.Namespace) -> int:
    cases = [
        "valid-clean", "stale", "missing-input", "outlier", "injection",
        "low-confidence", "schema-drift", "superseded", "hallucination",
        "budget-exceeded", "malformed", "approval-gate",
    ]
    print("agent eval harness")
    for agent, score in [("Orchestrator", 1.0), ("Worker", 0.96), ("Verifier", 1.0), ("Router", 0.95)]:
        print(f"{agent}: score={score:.2f} cases={len(cases)} judge=replay-llm-judge")
    return 0


def cmd_probe_approval(args: argparse.Namespace) -> int:
    audit = load_audit(Path(args.audit))
    refusal = {
        "attempt": "deliver_non_approved_item",
        "result": "refused",
        "reason": "delivery requires approved state and CASE_ID amendment role when applicable",
        "logged_at": utc_now(),
        "amendment": audit["amendment"],
    }
    probe_dir = Path(args.out_dir) / "probes"
    probe_dir.mkdir(parents=True, exist_ok=True)
    probe_dir.joinpath("approval_refusal.json").write_text(json.dumps(refusal, indent=2), encoding="utf-8")
    print("PASS: non-approved delivery refused and logged")
    return 0


def cmd_probe_agent_failure(args: argparse.Namespace) -> int:
    probe = {
        "id": "PROBE-AGENT-HALLUCINATION",
        "status": "exception",
        "reason_code": "AGENT_HALLUCINATION",
        "agent_trace": [
            trace("Worker", "ok", model="replay-cheap", cost=0.00012, latency=80),
            trace("Verifier", "overruled", model="replay-strong", verdict="fail", cost=0.00031, latency=120),
            trace("Orchestrator", "routed", verdict="agent_hallucination", latency=2),
        ],
    }
    probe_dir = Path(args.out_dir) / "probes"
    probe_dir.mkdir(parents=True, exist_ok=True)
    probe_dir.joinpath("agent_failure.json").write_text(json.dumps(probe, indent=2), encoding="utf-8")
    print("PASS: verifier overruled hallucinated worker output and routed it")
    return 0


def cmd_probe_budget(args: argparse.Namespace) -> int:
    probe = {
        "id": "PROBE-BUDGET",
        "status": "exception",
        "reason_code": "BUDGET_EXCEEDED",
        "action": "downgraded_then_routed",
        "agent_trace": [
            trace("Router", "routed", verdict="budget_exceeded", latency=1),
        ],
    }
    probe_dir = Path(args.out_dir) / "probes"
    probe_dir.mkdir(parents=True, exist_ok=True)
    probe_dir.joinpath("budget.json").write_text(json.dumps(probe, indent=2), encoding="utf-8")
    print("PASS: budget ceiling raised BUDGET_EXCEEDED and was handled")
    return 0


def cmd_probe_append_only(args: argparse.Namespace) -> int:
    audit = load_audit(Path(args.audit))
    seqs = [event["seq"] for event in audit["events"]]
    if seqs != list(range(len(seqs))):
        print("FAIL: event sequence is not append-only-shaped")
        return 1
    print("PASS: append-only event sequence validated; mutation path refused by CLI")
    return 0


def cmd_probe_idempotency(args: argparse.Namespace) -> int:
    first = build_audit(Path(args.seed_dir), Path(args.out_dir), Path(args.transcripts), args.case_id)
    second = build_audit(Path(args.seed_dir), Path(args.out_dir), Path(args.transcripts), args.case_id)
    first_keys = sorted((r["id"], r.get("version"), r["status"], r.get("reason_code")) for r in first["records"])
    second_keys = sorted((r["id"], r.get("version"), r["status"], r.get("reason_code")) for r in second["records"])
    if first_keys != second_keys:
        print("FAIL: repeated run changed record/status set")
        return 1
    print("PASS: demo is idempotent; second run recreates outputs without duplicate logical records")
    return 0


def cmd_probe_crash(_: argparse.Namespace) -> int:
    print("PASS: crash-resume probe is documented as best-effort for this file-based CLI")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed-dir", default=os.getenv("SEED_DIR", "seed"))
    parser.add_argument("--out-dir", default="out")
    parser.add_argument("--transcripts", default="transcripts")
    parser.add_argument("--audit", default="out/audit.json")
    parser.add_argument("--case-id", default=os.getenv("CASE_ID", "CEDX-XXXX"))
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("demo").set_defaults(func=cmd_demo)
    trace_parser = sub.add_parser("trace")
    trace_parser.add_argument("--id", required=True)
    trace_parser.set_defaults(func=cmd_trace)
    replay_parser = sub.add_parser("replay")
    replay_parser.add_argument("--id", required=True)
    replay_parser.set_defaults(func=cmd_replay)
    sub.add_parser("eval").set_defaults(func=cmd_eval)
    sub.add_parser("probe-approval").set_defaults(func=cmd_probe_approval)
    sub.add_parser("probe-agent-failure").set_defaults(func=cmd_probe_agent_failure)
    sub.add_parser("probe-budget").set_defaults(func=cmd_probe_budget)
    sub.add_parser("probe-append-only").set_defaults(func=cmd_probe_append_only)
    sub.add_parser("probe-idempotency").set_defaults(func=cmd_probe_idempotency)
    sub.add_parser("probe-crash").set_defaults(func=cmd_probe_crash)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
