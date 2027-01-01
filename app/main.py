# Run the complete application from the project root:

from app.services.incident_service import IncidentService

from app.config.config_loader import ConfigLoader
from app.ingestion.connectors.jira_connector import JiraConnector

from app.ingestion.ingestion_processor.normalizer import EventNormalizer
from app.ingestion.storage.repisotory import EventRepository 
from app.ingestion.pipeline import IngestionPipeline 
from app.agents.graph import  investigation_graph



def main():
    # config = ConfigLoader()
    # sources = config.get_sources()

    # for name, settings in sources.items():
    #     if settings["enabled"]:
    #         print(f"Initializing connector: {name}")

    # config = ConfigLoader()

    # jira_config = config.get_source("jira")

    # connectors = []

    # if jira_config and jira_config["enabled"]:
    #     connectors.append(JiraConnector(jira_config))

    # repository = EventRepository()
    # normalizer = EventNormalizer()

    # pipeline = IngestionPipeline(
    #     connectors[0],
    #     normalizer,
    #     repository,
    #     "jira"
    # )

    # try:
    #     print(pipeline.run())
    # finally:
    #     repository.close()
    initial_state = {
        "incident": {
            "incident_id": "PLAYER-101",
            "platform": "iOS",
            "component": "AVPlayer",
            "error_code": "-11848",
            "description": "Playback failure"
        }
    }

    result = investigation_graph.invoke(initial_state)

    print("\n========== FINAL STATE ==========")

    for key, value in result.items():
        print(f"\n{key}: {value}")


    # incident = Incident(
    #     platform="iOS",
    #     player="AVPlayer",
    #     error_code="-11800",
    #     description=(
    #         "Playback fails during video startup. "
    #         "Some users receive playback failure "
    #         "in Delhi region."
    #     ),
    #     region="Delhi",
    #     app_version="8.2.1"
    # )
    # incident_service = IncidentService()
    # result = incident_service.report_incident(
    #     incident
    # )
    # print("\n========== INVESTIGATION REPORT ==========\n")
    # print(result["investigation_report"])

    # print("\n==========================================\n")


if __name__ == "__main__":
    main()


