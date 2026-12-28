from datetime import datetime
from ingestion.models.event import IncidentEvent


class EventNormalizer:

    def normalize_content(self, source, record):

        if source == "jira":

            fields = record.get("fields", {})

            return IncidentEvent(
                event_id=record["key"],
                source="jira",
                event_type=fields.get(
                    "issuetype", {}
                ).get("name", "engineering_issue"),

                timestamp=datetime.fromisoformat(
                    fields["created"].replace("Z", "+00:00")
                ),

                platform="iOS",
                error_message=fields.get("summary"),

                raw_data=record
            )

        raise ValueError(f"Unsupported source: {source}")