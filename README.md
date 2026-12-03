# Automated Project Risk & Dependency Radar

An AI-powered Program Management tool that cross-references structured task trackers (Jira CSVs) against unstructured team communications (Slack logs and meeting notes) to detect **silent blockers**, **scope creep**, and **schedule slippage** before they derail a launch.

---

## How the AI Works (Architecture & Methods)

Instead of asking a chatbot to loosely summarize notes, this pipeline uses **three deliberate AI engineering methods** to ensure reliability and prevent hallucinations:

1. **Cross-Source Context Grounding:** Merges structured ticket dates (`jira_tasks.csv`) with messy human chatter (`slack_logs.txt`, `meeting_notes.md`) into a single audit prompt so the AI spots contradictions between official statuses and reality.
2. **Deterministic Structured Outputs (Pydantic Schemas):** Forces the Gemini model (`temperature=0.1`) to return strict JSON matching a predefined schema (`src/schemas.py`). Every flagged risk *must* include an exact quote (`evidence`) from the logs, an affected ticket ID, a severity rating, and an owner.
3. **Automated Evaluation Harness (`evals/`):** A test script runs the pipeline against known "planted" project risks to measure **Recall** and verify the AI doesn't miss critical dependencies or invent false alarms.

```mermaid
graph LR
    A[Jira CSV] --> D[Context Aggregator]
    B[Slack Logs] --> D
    C[Meeting Notes] --> D
    D --> E[Gemini 3.5 Flash-Lite + Pydantic Schema]
    E --> F[Validated JSON Risk Data]
    F --> G[Executive RAG Report]
    F --> H[Team Action Digest]
```

---

## Example: Input vs. AI Output

### 1. The Messy Inputs (`/sample_data`)
* **Jira Tracker:** Lists `PROJ-102 (Mobile Checkout UI)` as **In Progress / On Track** for Dec 12.
* **Slack Log:** Engineer Alex mentions `PROJ-101 (Auth API)` is delayed until Dec 14, and Priya pauses work on `PROJ-102`.
* **Meeting Notes:** Marcus agrees to add PDF invoice generation to `PROJ-105` without moving the Dec 15 deadline.

### 2. Intermediate AI Reasoning (Structured JSON)
Before generating prose, the AI extracts auditable, machine-readable risk objects:
```json
{
  "overall_rag_status": "Red",
  "risks": [
    {
      "risk_id": "R-01",
      "category": "Silent Blocker",
      "severity": "High",
      "affected_tickets": ["PROJ-102", "PROJ-101"],
      "summary": "Mobile Checkout UI integration is paused due to a delay in the Auth API v2 migration.",
      "evidence": "Alex: Won't have endpoints ready until Dec 14 at the earliest. Priya: I'll pause wiring up the Mobile Checkout screens",
      "recommended_action": "Update PROJ-102 status to Blocked and adjust Dec 12 target date.",
      "owner": "Priya"
    }
  ]
}
```

### 3. Final Stakeholder Outputs (`/output`)
The script automatically formats that JSON into two audience-specific reports:
* **[Executive Status Report](output/executive_status_report.md):** High-level Red/Amber/Green health, top risks with direct evidence quotes, and leadership trade-off decisions.
* **[Team Action-Item Digest](output/team_action_digest.md):** Owner-tagged follow-ups to clean up stale Jira tickets.

---

## How to Run It Yourself
1. Clone the repository and install dependencies:
   ```bash
   py -m pip install -r requirements.txt
   ```
2. Add your Gemini API key to a `.env` file:
   ```text
   GEMINI_API_KEY=your_api_key_here
   ```
3. Generate reports and run the accuracy evaluation:
   ```bash
   py main.py
   py -m evals.evaluate
   ```
