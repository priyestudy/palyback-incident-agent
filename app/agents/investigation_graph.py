from typing import TypedDict

from langgraph.graph import StateGraph, START, END
from app.services.rag_service import RAGService
from app.services.llm_service import LLMService
class InvestigationState(TypedDict):
    incident: dict
    historical_context: str
    investigation_report: str


class InvestigationGraph:
    def __init__(self):
        self.rag_service = RAGService()
        self.llm_service = LLMService()
        self.graph = self._build_graph()

    def retrieve_evidence(
        self,
        state: InvestigationState
    ):
        incident = state["incident"]
        query = f"""
        Platform: {incident['platform']}
        Player: {incident['player']}
        Error: {incident['error_code']}
        Description: {incident['description']}
        Region: {incident['region']}
        App version: {incident['app_version']}
        """
        documents = (
            self.rag_service.retrieve_similar_incidents(
                query=query,
                k=3
            )
        )

        historical_context = ""
        for document in documents:
            historical_context += (
                f"\nHistorical incident: "
                f"{document.metadata.get('incident_id')}\n"
                f"Category: "
                f"{document.metadata.get('category')}\n"
                f"{document.page_content}\n"
            )
        return {
            "historical_context": historical_context
        }

    def analyse_incident(
        self,
        state: InvestigationState
    ):
        incident = state["incident"]
        report = self.llm_service.investigate(
            incident=str(incident),
            historical_context=state["historical_context"]
        )
        return {
            "investigation_report": report
        }

    def _build_graph(self):
        builder = StateGraph(InvestigationState)
        builder.add_node(
            "retrieve_evidence",
            self.retrieve_evidence
        )
        builder.add_node(
            "analyse_incident",
            self.analyse_incident
        )
        builder.add_edge(
            START,
            "retrieve_evidence"
        )

        builder.add_edge(
            "retrieve_evidence",
            "analyse_incident"
        )

        builder.add_edge(
            "analyse_incident",
            END
        )
        app = builder.compile()
        launch_graph(app)
        return app

    def run(self, incident: dict):
        initial_state = {
            "incident": incident,
            "historical_context": "",
            "investigation_report": ""
        }
        return self.graph.invoke(initial_state)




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