# MortgageFlow AI – Enterprise Multi-Agent Mortgage Processing Platform

> **CEDX AI Agent Fleet Technical Assessment**

**CASE_ID:** CEDX-2B6A8C

MortgageFlow AI is an enterprise-grade AI-powered mortgage processing platform that orchestrates multiple specialized AI agents to automate mortgage application processing while maintaining strong governance, auditability, and human oversight.

Built using **FastAPI**, **LangGraph**, **Groq LLM**, **React**, and **SQLite**, the platform demonstrates how Generative AI can be safely integrated into regulated financial workflows through independent verification, deterministic validation, audit trails, budget controls, and human-in-the-loop decision making.

---

# Why MortgageFlow AI?

Traditional mortgage processing relies on manual review, multiple approval stages, and strict regulatory compliance. While Large Language Models can significantly accelerate document understanding and decision support, financial institutions require strong governance before AI-generated recommendations can be trusted.

MortgageFlow AI demonstrates how enterprise AI systems can combine autonomous reasoning with deterministic validation, independent verification, audit logging, and human oversight to build trustworthy AI workflows suitable for regulated environments.

The project emphasizes not only AI capability, but also operational transparency, explainability, and governance—key requirements for deploying AI in real-world financial systems.

---

# Project Highlights

- Multi-Agent AI Workflow using LangGraph
- Mortgage Application Processing Pipeline
- Groq Llama Models for AI Reasoning
- Independent AI Verification
- Hallucination Detection
- Prompt Version Tracking
- Budget Enforcement
- Workflow Cost Tracking
- Token Usage Tracking
- Latency Monitoring
- Intelligent Retry Strategy
- Human Review & Exception Queue
- Complete Audit Trail
- Agent Trace Timeline
- Interactive React Dashboard
- FastAPI REST APIs

---

# Solution Architecture

```mermaid
flowchart LR

    subgraph USER["User Layer"]
        U[Mortgage Operations User]
    end

    subgraph FRONTEND["Frontend"]
        UI["React Dashboard

• Applications
• Dashboard
• Audit Timeline
• Trace Timeline
• Exception Queue"]
    end

    subgraph BACKEND["FastAPI Backend"]

        API["REST API"]

        APP["Application Service"]

        WF["LangGraph Workflow"]

        GOV["Governance Services

Hallucination Detection
Budget Enforcement
Prompt Tracking"]

        AUDIT["Audit Service"]

        EX["Exception Service"]
    end

    subgraph AGENTS["AI Agent Fleet"]

        INTAKE["Intake Agent"]

        ORCH["Orchestrator Agent"]

        WORKER["Worker Agent"]

        VERIFY["Verifier Agent"]

        RETRY["Retry Agent"]

        APPROVAL["Approval Agent"]

        QUEUE["Exception Queue"]
    end

    subgraph DATABASE["SQLite Database"]

        APPLICATIONS[(Applications)]

        TRACES[(Agent Traces)]

        EVENTS[(Audit Events)]

        APPROVALS[(Approval History)]

        EXCEPTIONS[(Exception Queue)]

    end

    subgraph LLM["AI Services"]

        GROQ["Groq LLM"]

        PROMPTS["Prompt Store"]

    end

    U --> UI

    UI --> API

    API --> APP

    APP --> WF

    WF --> INTAKE

    INTAKE --> ORCH

    ORCH --> WORKER

    WORKER --> GOV

    GOV --> VERIFY

    VERIFY --> APPROVAL

    VERIFY --> RETRY

    RETRY --> WORKER

    VERIFY --> QUEUE

    APPROVAL --> APPLICATIONS

    WORKER --> TRACES

    VERIFY --> TRACES

    INTAKE --> EVENTS

    ORCH --> EVENTS

    APPROVAL --> APPROVALS

    QUEUE --> EXCEPTIONS

    WORKER -.-> GROQ

    VERIFY -.-> GROQ

    GROQ -.-> PROMPTS

```

---

# AI Agent Workflow

```mermaid
flowchart LR

A[Mortgage Application]

--> B[Intake Agent]

--> C[Orchestrator Agent]

--> D[Worker Agent]

--> E[Hallucination Detection]

--> F[Verifier Agent]

F -- PASS --> G[Approval Agent]

G --> H[Application Approved]

F -- FAIL --> I[Retry Agent]

I --> D

F -- NEEDS_HUMAN --> J[Exception Queue]

D --> K[Budget Enforcement]

K -- Budget OK --> F

K -- Budget Exceeded --> J
```

---

# Technology Stack

## Backend

- Python
- FastAPI
- LangGraph
- LangChain
- SQLAlchemy
- SQLite
- Pydantic
- Groq SDK

---

## Frontend

- React
- Vite
- JavaScript
- CSS
- Lucide React

---

## AI Models

- Llama 3.3 70B Versatile
- Llama 3.1 8B Instant

---

## Database

- SQLite
- SQLAlchemy ORM

---

## Development Tools

- Git
- GitHub
- Swagger UI
- VS Code

---

# AI Governance Features

MortgageFlow AI has been designed around enterprise AI governance principles rather than functioning solely as an LLM-powered application. Every AI decision is measurable, traceable, and auditable throughout the workflow lifecycle.

---

## Multi-Agent Architecture

The platform uses specialized AI agents, each responsible for a distinct stage of the mortgage processing pipeline.

| Agent | Responsibility |
|-------|----------------|
| Intake Agent | Validates and transforms incoming mortgage requests |
| Orchestrator Agent | Determines workflow routing and processing path |
| Worker Agent | Generates underwriting recommendations using the selected LLM |
| Verifier Agent | Independently validates Worker recommendations |
| Retry Agent | Reprocesses applications after verification failures |
| Approval Agent | Finalizes approved mortgage applications |
| Exception Queue | Routes blocked or uncertain applications for human review |

---

## Hallucination Detection

Before an AI recommendation reaches the Verifier Agent, deterministic validation compares structured AI outputs with the original mortgage application.

The validation layer prevents:

- Fabricated loan amounts
- Incorrect application identifiers
- Unsupported applicant information
- Invalid structured outputs
- Inconsistent recommendation data

Applications failing validation are immediately routed to the Exception Queue.

---

## Independent AI Verification

Every recommendation generated by the Worker Agent is independently reviewed by the Verifier Agent.

Possible verification outcomes include:

- PASS
- FAIL
- NEEDS_HUMAN

Only verified recommendations proceed to approval.

---

## Prompt Version Tracking

Each AI execution records:

- Prompt Version
- Model Used
- Prompt Metadata

Prompt version tracking enables:

- Prompt governance
- Model reproducibility
- Prompt auditing
- Controlled prompt evolution

---

## Budget Enforcement

MortgageFlow AI continuously tracks workflow resource consumption.

Tracked metrics include:

- Total Workflow Cost
- Total Workflow Tokens

Configurable workflow limits ensure processing remains within predefined AI budgets.

Applications exceeding configured thresholds are automatically routed to the Exception Queue.

---

## Workflow Metrics

Each AI execution records:

- Input Tokens
- Output Tokens
- Total Tokens
- Latency
- Estimated Cost

These metrics are displayed directly within the Agent Trace Timeline.

---

## Retry Strategy

If the Verifier Agent rejects a recommendation:

1. Retry counter increments.
2. Worker Agent executes again.
3. Recommendation is regenerated.
4. Verification repeats.
5. Applications exceeding the retry threshold are escalated for manual review.

---

## Audit & Traceability

Every workflow action is permanently recorded.

Each trace contains:

- Agent
- Model
- Prompt Version
- Status
- Verdict
- Latency
- Token Usage
- Estimated Cost
- Retry Count
- Timestamp

This provides complete workflow traceability for governance and compliance.

---

# Database Design

MortgageFlow AI uses SQLite with SQLAlchemy ORM for persistence.

The primary entities are:

| Entity | Purpose |
|---------|----------|
| Application | Stores mortgage application information |
| AgentTrace | Captures execution metrics for every AI agent |
| AuditEvent | Stores workflow activity history |
| ApprovalHistory | Records final approval decisions |
| ExceptionQueue | Stores applications requiring human review |

---

# REST API

## Applications

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | `/applications/process` | Process a mortgage application |
| GET | `/applications` | Retrieve all applications |
| GET | `/applications/{record_id}` | Retrieve application details |

---

## Audit

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/audit/{record_id}` | Retrieve audit history |

---

## Agent Traces

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/traces/{record_id}` | Retrieve AI execution timeline |

---

## Exceptions

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/exceptions` | Retrieve exception queue |

---

## Approval History

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/approval` | Retrieve approval history |

---

## Health

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/health` | Retrieve platform health status |

---

# Frontend

The React dashboard provides real-time visibility into every mortgage workflow.

Key capabilities include:

- Mortgage Dashboard
- Workflow Health Metrics
- Application List
- Application Details
- Audit Timeline
- Agent Trace Timeline
- Budget Enforcement Visibility
- Prompt Version Display
- Cost Tracking
- Token Tracking
- Latency Metrics
- Approval Status
- Exception Queue

---

# Project Structure

```text
cedx-tiny-kit/

├── backend/
│
│   ├── app/
│   │
│   ├── agents/
│   ├── ai/
│   ├── api/
│   ├── config/
│   ├── database/
│   ├── models/
│   ├── prompts/
│   ├── repositories/
│   ├── services/
│   ├── state/
│   ├── utils/
│   └── main.py
│
│   └── requirements.txt
│
├── frontend/
│
│   ├── src/
│   │
│   ├── api/
│   ├── assets/
│   ├── components/
│   ├── pages/
│   ├── App.jsx
│   └── main.jsx
│
│   └── package.json
│
├── screenshots/
│
├── README.md
│
└── .gitignore
```

---

# Installation

## Clone Repository

```bash
git clone <repository-url>

cd cedx-tiny-kit
```

---

## Backend Setup

```bash
cd backend

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt

uvicorn app.main:app --reload
```

Backend:

```
http://localhost:8000
```

Swagger Documentation:

```
http://localhost:8000/docs
```

---

## Frontend Setup

```bash
cd frontend

npm install

npm run dev
```

Frontend:

```
http://localhost:5173
```

---

# Sample Workflow

1. Mortgage application is received.
2. Intake Agent validates the request.
3. Orchestrator Agent determines the workflow path.
4. Worker Agent generates an underwriting recommendation.
5. Hallucination Detection validates AI-generated structured data.
6. Budget Enforcement validates workflow limits.
7. Verifier Agent independently reviews the recommendation.
8. Approval Agent approves verified applications.
9. Retry Agent reprocesses failed recommendations when applicable.
10. Exception Queue handles blocked or uncertain applications.
11. Audit Trail records every workflow action.
12. Agent Trace Timeline records AI execution metrics.

# Project Screenshots

The following screenshots demonstrate the core capabilities of MortgageFlow AI.

---

## Dashboard

The dashboard provides a real-time overview of mortgage processing activity, workflow health, approval statistics, and recent application activity.

![Dashboard](screenshots/dashboard.png)

---

## Applications

The Applications page displays all mortgage applications with their processing status, owner, category, loan amount, and workflow progress.

![Applications](screenshots/applications.png)

---

## Application Details

The Application Details page provides comprehensive information about an individual mortgage application, including audit history and AI agent execution details.

![Application Details](screenshots/application-details.png)

---

## Audit Timeline

The Audit Timeline records every workflow event throughout the mortgage application lifecycle, providing complete operational traceability.

![Audit Timeline](screenshots/audit-timeline.png)

---

## Agent Trace Timeline

The Agent Trace Timeline provides detailed execution metrics for every AI agent, including:

- Model Used
- Prompt Version
- Input Tokens
- Output Tokens
- Latency
- Estimated Cost
- Retry Count
- Agent Status
- Verification Verdict

![Agent Trace Timeline](screenshots/trace-timeline.png)

---

## Exception Queue

Applications that fail verification, exceed governance policies, or require manual intervention are automatically routed to the Exception Queue.

![Exception Queue](screenshots/exception-queue.png)

---

# Roadmap

Future enhancements planned for MortgageFlow AI include:

## Infrastructure

- Docker containerization
- PostgreSQL database support
- Redis caching
- Kubernetes deployment
- Infrastructure as Code

---

## Security

- JWT Authentication
- OAuth2 Integration
- Role-Based Access Control (RBAC)
- API Rate Limiting
- Secret Management

---

## AI Governance

- Multi-model routing
- Prompt registry and version management
- Automated prompt evaluation
- Model performance benchmarking
- Confidence calibration
- Explainable AI reporting

---

## Observability

- OpenTelemetry integration
- Prometheus metrics
- Grafana dashboards
- Distributed tracing
- Centralized logging

---

## Workflow Enhancements

- Streaming workflow execution
- Parallel agent execution
- Multi-tenant architecture
- Event-driven processing
- Notification services
- Workflow scheduling

---

## Frontend

- Dark mode
- Advanced analytics dashboard
- Real-time workflow monitoring
- Interactive workflow visualization
- Exportable audit reports
- Enhanced search and filtering

---

# Design Principles

MortgageFlow AI was designed around the following engineering principles:

- Separation of Concerns
- Service-Oriented Architecture
- Repository Pattern
- Deterministic AI Validation
- Human-in-the-Loop Decision Making
- Explainability
- Enterprise AI Governance
- Auditability
- Scalability
- Extensibility

---

# Assignment Objectives Covered

This implementation demonstrates:

- Multi-Agent AI Workflow
- LangGraph-based Agent Orchestration
- Enterprise AI Governance
- Independent AI Verification
- Hallucination Detection
- Prompt Version Tracking
- Workflow Cost Monitoring
- Token Usage Tracking
- Budget Enforcement
- Human Review Queue
- Retry Strategy
- Audit Trail
- Agent Traceability
- Approval History
- Interactive React Dashboard
- FastAPI REST APIs

---

# Acknowledgements

This project was developed as part of the **CEDX AI Agent Fleet Technical Assessment**.

The implementation demonstrates how modern Generative AI systems can be integrated into enterprise mortgage processing while maintaining transparency, governance, reliability, and human oversight.

---

# Author

**Joel Martin**

B.Tech in Artificial Intelligence & Data Science

Generative AI Software Developer


---

# License

This project is intended for educational purposes and technical evaluation as part of the **CEDX AI Agent Fleet Technical 