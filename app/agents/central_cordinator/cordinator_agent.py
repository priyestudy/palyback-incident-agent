
from app.agents.state import InvestigationState

def coordinator_node(state: InvestigationState):
    print("\n[COORDINATOR] Evaluating investigation state")
    if not state.get("evidence_analysis"):
        next_agent = "evidence"

    elif not state.get("root_cause"):
        next_agent = "rca"

    elif not state.get("remediation"):
        next_agent = "remediation"

    elif not state.get("final_report"):
        next_agent = "reporting"

    else:
        next_agent = "done"

    print(f"[COORDINATOR] Next task: {next_agent}")

    return {
        "next_agent": next_agent,
        "current_step": "coordinator"
    }