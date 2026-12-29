
import json

from sqlalchemy import (
    create_engine,
    Column,
    Integer,
    String,
    Text,
    DateTime,
    UniqueConstraint
)

from sqlalchemy.orm import declarative_base, sessionmaker


Base = declarative_base()


class EventRecord(Base):

    __tablename__ = "events"

    id = Column(Integer, primary_key=True, autoincrement=True)

    source = Column(String(50), nullable=False)
    event_id = Column(String(255), nullable=False)

    event_type = Column(String(100))
    timestamp = Column(DateTime(timezone=True))

    normalized_data = Column(Text, nullable=False)
    raw_data = Column(Text, nullable=False)

    __table_args__ = (
        UniqueConstraint(
            "source",
            "event_id",
            name="uq_source_event"
        ),
    )


class EventRepository:

    def __init__(self, db_url="sqlite:///ingestion.db"):

        self.engine = create_engine(db_url)

        Base.metadata.create_all(self.engine)

        self.Session = sessionmaker(
            bind=self.engine,
            expire_on_commit=False
        )

    def save_if_new(self, event):

        with self.Session() as session:

            existing = session.query(EventRecord).filter_by(
                source=event.source,
                event_id=event.event_id
            ).first()

            if existing:
                return False

            record = EventRecord(
                source=event.source,
                event_id=event.event_id,
                event_type=event.event_type,
                timestamp=event.timestamp,
                normalized_data=event.model_dump_json(),
                raw_data=json.dumps(event.raw_data, default=str)
            )

            session.add(record)

            try:
                session.commit()
                return True

            except Exception:
                session.rollback()
                raise

    def get_by_source(self, source):

        with self.Session() as session:

            return session.query(EventRecord).filter_by(
                source=source
            ).all()

    def close(self):
        self.engine.dispose()
