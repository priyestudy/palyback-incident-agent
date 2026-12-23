from langchain_core.documents import Document

from app.services.rag_service import RAGService

import os
import sys

print("Current directory:", os.getcwd())
print("Python path:", sys.path)

historical_incidents = [
    Document(
        page_content="""
        Incident: INC-101
        Platform: iOS
        Player: AVPlayer
        Error: -11800
        Symptoms:
        Playback failed while loading video content.
        CDN requests returned HTTP 403.

        Root cause:
        CDN authorization token expired.

        Resolution:
        Corrected token refresh handling before requesting
        the media segments.

        Category: CDN
        """,
        metadata={
            "incident_id": "INC-101",
            "category": "CDN",
            "platform": "iOS"
        }
    ),

    Document(
        page_content="""
        Incident: INC-102

        Platform: iOS
        Player: AVPlayer
        Error: -11819

        Symptoms:
        Playback interrupted during video streaming.

        Root cause:
        Incorrect handling of AVPlayer item failure
        notifications.

        Resolution:
        Improved player state management and retry handling.

        Category: FE
        """,
        metadata={
            "incident_id": "INC-102",
            "category": "FE",
            "platform": "iOS"
        }
    ),

    Document(
        page_content="""
        Incident: INC-103

        Platform: iOS
        Player: AVPlayer
        Error: Manifest parsing failure.

        Symptoms:
        HLS stream could not be loaded successfully.

        Root cause:
        Invalid media playlist response from origin.

        Resolution:
        Corrected manifest generation and validated
        playlist response.

        Category: MANIFEST
        """,
        metadata={
            "incident_id": "INC-103",
            "category": "MANIFEST",
            "platform": "iOS"
        }
    ),

    Document(
        page_content="""
        Incident: INC-104

        Platform: iOS
        Player: AVPlayer

        Symptoms:
        Playback initialization failed because the
        playback configuration API returned HTTP 500.

        Root cause:
        Backend playback configuration service failure.

        Resolution:
        Fixed the API service and added retry handling.

        Category: API
        """,
        metadata={
            "incident_id": "INC-104",
            "category": "API",
            "platform": "iOS"
        }
    ),

    Document(
        page_content="""
        Incident: INC-105

        Platform: iOS
        Player: AVPlayer

        Symptoms:
        Video buffering increased significantly in one region.

        Root cause:
        CDN edge node performance degradation.

        Resolution:
        Traffic was redirected to a healthy CDN edge.

        Category: CDN
        """,
        metadata={
            "incident_id": "INC-105",
            "category": "CDN",
            "platform": "iOS"
        }
    )
]


def seed_database():

    rag_service = RAGService()

    rag_service.add_documents(historical_incidents)


if __name__ == "__main__":
    seed_database()