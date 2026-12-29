#Responsibility: This class is the entry point for incident reporting. 
# It prepares the incident and starts the investigation workflow.
from app.models.incident import IncidentEvent
from app.agents.investigation_graph import InvestigationGraph


class IncidentService:

    def __init__(self):

        self.investigation_graph = InvestigationGraph()

    def report_incident(self, incident: IncidentEvent):

        print("\nIncident received:", incident.incident_id)

        incident_data = incident.model_dump(mode="json")

        result = self.investigation_graph.run(
            incident_data
        )

        return result