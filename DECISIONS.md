# Decisions

## Workflow Design
The solution uses a LangGraph-based multi-agent workflow instead of a sequential pipeline. This makes retries, conditional routing, approvals, and exception handling easier to manage and extend.

## AI Governance
The platform includes hallucination detection, independent verification, prompt version tracking, budget enforcement, and complete audit logging to improve trustworthiness and traceability of AI-generated recommendations.

## Model Routing
The Worker Agent selects the appropriate Groq Llama model based on application complexity. Model usage, latency, token consumption, and estimated cost are captured for every AI execution.

## Persistence
SQLite was chosen to keep the Tiny Kit lightweight and easy to run without additional infrastructure. SQLAlchemy repositories separate persistence logic from business logic.

## CASE_ID
Default local value is **CEDX-2B6A8C**. The workflow applies the assigned amendment with:

- **Role:** `risk_officer`
- **Threshold:** `10000`

## Future Improvements
For production deployments, the platform can be extended with PostgreSQL, Docker, authentication, RBAC, CI/CD, OpenTelemetry, and Kubernetes while keeping the existing multi-agent architecture unchanged.