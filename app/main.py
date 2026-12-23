# Run the complete application from the project root:

from app.models.incident import Incident
from app.services.incident_service import IncidentService


def main():
    incident = Incident(
        platform="iOS",
        player="AVPlayer",
        error_code="-11800",
        description=(
            "Playback fails during video startup. "
            "Some users receive playback failure "
            "in Delhi region."
        ),
        region="Delhi",
        app_version="8.2.1"
    )
    incident_service = IncidentService()
    result = incident_service.report_incident(
        incident
    )
    print("\n========== INVESTIGATION REPORT ==========\n")
    print(result["investigation_report"])

    print("\n==========================================\n")


if __name__ == "__main__":
    main()