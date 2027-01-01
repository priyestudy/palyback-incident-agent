from typing import TypedDict, Any


class InvestigationState(TypedDict, total=False):
    # Original incident information
    incident: dict[str, Any]
    evidence_records: list[dict[str, Any]]

    # Investigation outputs
    evidence_analysis: str
    root_cause: str
    remediation: str
    final_report: str

    # Coordinator decisions
    next_agent: str
    decision_reason: str

    # Workflow status
    current_step: str
    errors: list[str]
