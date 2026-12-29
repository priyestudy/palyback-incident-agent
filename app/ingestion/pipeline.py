
from app.ingestion.ingestion_processor.normalizer import EventNormalizer
from app.ingestion.storage.repisotory import EventRepository


class IngestionPipeline:

    def __init__(self, connector, normalizer, repository,source: str):
        self.connector = connector
        self.source = source

        self.normalizer = normalizer
        self.repository = repository

    def run(self) -> dict:
        """
        Execute the ingestion pipeline.
        """

        # Step 1: Fetch raw records from the source
        raw_records = self.connector.fetch_events()

        total_records = len(raw_records)
        saved_records = 0
        duplicate_records = 0
        failed_records = 0
        print(dict)

        # Step 2: Process each record
        for raw_record in raw_records:

            try:
                # Step 3: Normalize raw record
                event = self.normalizer.normalize_content(
                    self.source,
                    raw_record
                )

                # Step 4: Persist only new events
                is_saved = self.repository.save_if_new(event)

                if is_saved:
                    saved_records += 1
                else:
                    duplicate_records += 1

            except Exception as error:
                failed_records += 1
                print(
                    f"Failed to process record: {error}"
                )

        # Step 5: Return ingestion summary
        return {
            "source": self.source,
            "total_records": total_records,
            "saved_records": saved_records,
            "duplicate_records": duplicate_records,
            "failed_records": failed_records
        }
