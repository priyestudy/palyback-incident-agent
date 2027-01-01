from typing import TypedDict, Any


class InvestigationState(TypedDict, total=False):
    incident: dict[str, Any]
    evidence_analysis: str
    root_cause: str
    remediation: str
    final_report: str
    next_agent: str
    current_step: str