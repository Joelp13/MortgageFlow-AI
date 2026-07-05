# SCOPE — push this during the live call (tracer checkpoint)

> Rename to `SCOPE.md`, fill in, commit + push during the Zoom. We record your
> GitHub **push receive-time** server-side as your authorship anchor.

- **Candidate name:** Joel Martin
- **CASE_ID (assigned live):** CEDX-2B6A8C
- **Industry chosen (from cedxsystems.com/workflows):** Mortgage & Lending
- **Tier:** Tiny Kit
- **Stack / language:** Python, FastAPI, LangGraph, Groq LLM, React, SQLite

---

## Amendment (compute from your CASE_ID)

```
H = sha256(CASE_ID)

role R      = ["risk_officer","legal_counsel","compliance","finance_controller"][ int(H[0],16) % 4 ]

threshold T = 10000 + (int(H[1:3],16) % 50) * 1000
```

- **My role R:** risk_officer
- **My threshold T:** 10000

---

# What I built (the 5 governed stages)

- [x] **Sources / Intake**
  - Parse mortgage application JSON feed
  - Normalize incoming application data
  - Validate required fields
  - Create application versions
  - Support structured intake pipeline

- [x] **Orchestration**
  - LangGraph workflow orchestration
  - Rule-based routing
  - Exception Queue
  - Complete reason code handling
  - Budget enforcement
  - Hallucination detection
  - Retry routing

- [x] **Assembly**
  - Groq LLM integration
  - Worker Agent structured output
  - JSON response validation
  - Prompt version tracking
  - Model routing
  - Abstain / exception path

- [x] **Review**
  - Independent Verifier Agent
  - Approval workflow
  - Human review queue
  - Approval state management
  - CASE_ID amendment (risk officer threshold)

- [x] **Delivery**
  - React dashboard
  - Audit timeline
  - Agent trace timeline
  - Approval history
  - Exception history
  - Audit export package
  - Health endpoint
  - Complete workflow replay using audit and trace records

---

# AI Governance Implemented

- Hallucination Detection
- Prompt Version Tracking
- Budget Enforcement
- Token Tracking
- Cost Tracking
- Latency Tracking
- Retry Strategy
- Human-in-the-loop Exception Queue
- Audit Trail
- Agent Trace Logging
- Approval History

---

# What I deliberately did NOT build (and why)

- Docker deployment (environment compatibility issue on local machine; application runs successfully using native FastAPI and React)
- PostgreSQL (SQLite was selected to keep the Tiny Kit lightweight)
- Authentication & RBAC (outside the assessment scope)
- Kubernetes deployment (future infrastructure enhancement)
- CI/CD pipeline (not required for the assessment)
- Production cloud deployment (focus remained on implementing the complete governed AI workflow)

---

# Project Outcome

The completed solution demonstrates an enterprise-style multi-agent mortgage processing platform using LangGraph orchestration, Groq LLMs, FastAPI, React, and SQLite with governance capabilities including hallucination detection, independent verification, prompt version tracking, budget enforcement, auditability, and human oversight.