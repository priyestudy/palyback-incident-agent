from langgraph.graph import StateGraph, START, END
from app.agents.central_cordinator.cordinator_agent import coordinator_node
from app.agents.state import InvestigationState


def evidence_node(state: InvestigationState):

    print("[EVIDENCE] Evidence analysis completed")

    return {
        "evidence_analysis": "Evidence collected and analysed"
    }


def rca_node(state: InvestigationState):

    print("[RCA] Root cause analysis completed")

    return {
        "root_cause": "Probable AVPlayer resource loading issue"
    }


def remediation_node(state: InvestigationState):

    print("[REMEDIATION] Recommendations prepared")

    return {
        "remediation": "Review AVPlayer asset loading and retry handling"
    }


def reporting_node(state: InvestigationState):

    print("[REPORTING] Incident report generated")

    return {
        "final_report": "Incident investigation completed successfully"
    }


def route_coordinator(state: InvestigationState):

    return state["next_agent"]


def build_graph():

    graph = StateGraph(InvestigationState)

    graph.add_node("coordinator", coordinator_node)
    graph.add_node("evidence", evidence_node)
    graph.add_node("rca", rca_node)
    graph.add_node("remediation", remediation_node)
    graph.add_node("reporting", reporting_node)

    graph.add_edge(START, "coordinator")

    # Conditional routing
    graph.add_conditional_edges(
        "coordinator",
        route_coordinator,
        {
            "evidence": "evidence",
            "rca": "rca",
            "remediation": "remediation",
            "reporting": "reporting",
            "done": END
        }
    )

    # Return control to coordinator
    graph.add_edge("evidence", "coordinator")
    graph.add_edge("rca", "coordinator")
    graph.add_edge("remediation", "coordinator")
    graph.add_edge("reporting", "coordinator")
    app = graph.compile()
    launch_graph(app)
    return app

from pathlib import Path
from langgraph.graph import StateGraph
import subprocess
def launch_graph(app):
    # Generate PNG bytes
    png_bytes = app.get_graph().draw_mermaid_png()

    # Create output directory
    output_dir = Path("output")
    output_dir.mkdir(parents=True, exist_ok=True)

    # Save graph image
    image_path = output_dir / "langgraph_workflow.png"
    image_path.write_bytes(png_bytes)

    print(f"Graph generated: {image_path}")

investigation_graph = build_graph()
