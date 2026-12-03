from datetime import date
from src.schemas import ProjectStatusAnalysis


def generate_markdown_reports(analysis: ProjectStatusAnalysis) -> tuple[str, str]:
    """Converts structured analysis into an Executive RAG report and a Team Action Digest."""
    today = date.today().isoformat()

    # 1. Executive RAG Summary
    exec_lines = [
        f"# Weekly Executive Status Report ({today})",
        f"**Overall Program Health:** `{analysis.overall_rag_status.upper()}`\n",
        "## Executive Summary",
        f"{analysis.executive_summary}\n",
        "## Top Program Risks & Discrepancies",
    ]

    for r in analysis.risks:
        tickets = ", ".join(r.affected_tickets) if r.affected_tickets else "Unassigned"
        exec_lines.extend([
            f"### [{r.severity}] {r.risk_id}: {r.category} ({tickets})",
            f"- **Issue:** {r.summary}",
            f"- **Evidence:** \"{r.evidence}\"",
            f"- **Mitigation:** {r.recommended_action} *(Owner: {r.owner})*\n",
        ])

    exec_lines.append("## Decisions Needed from Leadership")
    for decision in analysis.decisions_needed:
        exec_lines.append(f"- [ ] {decision}")

    # 2. Team Action-Item Digest
    team_lines = [
        f"# Team Sync & Tracker Hygiene Digest ({today})",
        "The following discrepancies were detected between our Jira board and recent team discussions:\n",
    ]

    for r in analysis.risks:
        team_lines.append(
            f"- **@{r.owner}** (`{', '.join(r.affected_tickets)}`): {r.recommended_action} "
            f"*(Flagged as {r.category})*"
        )

    return "\n".join(exec_lines), "\n".join(team_lines)
