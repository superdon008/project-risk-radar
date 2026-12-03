from typing import List, Literal
from pydantic import BaseModel, Field


class DetectedRisk(BaseModel):
    risk_id: str = Field(
        description="Unique short ID, e.g., R-01"
    )
    category: Literal[
        "Silent Blocker", "Scope Creep", "Schedule Slippage"
    ]
    severity: Literal["High", "Medium", "Low"]
    affected_tickets: List[str] = Field(
        description="List of Jira ticket IDs impacted, e.g., ['PROJ-102']"
    )
    summary: str = Field(
        description="Clear, 1-sentence description of the risk"
    )
    evidence: str = Field(
        description="Exact quote or reference from chat/notes proving the discrepancy"
    )
    recommended_action: str = Field(
        description="Concrete next step for the PM or owner"
    )
    owner: str = Field(
        description="Person responsible for resolving or clarifying the issue"
    )


class ProjectStatusAnalysis(BaseModel):
    overall_rag_status: Literal["Red", "Amber", "Green"]
    executive_summary: str = Field(
        description="3-sentence high-level status update for leadership"
    )
    risks: List[DetectedRisk]
    decisions_needed: List[str] = Field(
        description="Key trade-offs or approvals required from leadership"
    )
