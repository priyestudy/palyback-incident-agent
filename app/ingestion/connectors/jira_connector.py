
import os
import requests

from requests.auth import HTTPBasicAuth
from app.ingestion.connectors.base_connector import BaseConnector


class JiraConnector(BaseConnector):

    source_name = "jira"

    def __init__(self, config):
        self.base_url = config["base_url"].rstrip("/")
        self.page_size = config.get("page_size", 100)

        self.email = os.getenv("JIRA_EMAIL")
        self.api_token = os.getenv("JIRA_API_TOKEN")

        if not self.email or not self.api_token:
            raise ValueError("Jira credentials are missing")

        self.auth = HTTPBasicAuth(
            self.email,
            self.api_token
        )

        self.session = requests.Session()
        self.session.auth = self.auth
        self.session.headers.update({
            "Accept": "application/json",
            "Content-Type": "application/json"
        })

        self.jql = config["jql"]

    def get_projects(self):

        url = f"{self.base_url}/rest/api/3/project/search"

        response = self.session.get(url, timeout=30)
        response.raise_for_status()

        projects = response.json().get("values", [])

        for project in projects:
            print(
                f"Name: {project.get('name')} | "
                f"Key: {project.get('key')} | "
                f"ID: {project.get('id')}"
            )

    def fetch_events(self):

        url = f"{self.base_url}/rest/api/3/search/jql"

        next_page_token = None
        print(url)
        all_issues = []

        while True:

            payload = {
                "jql": self.jql,
                "maxResults": self.page_size,
                "fields": [
                    "summary",
                    "description",
                    "issuetype",
                    "project",
                    "status",
                    "priority",
                    "created",
                    "updated",
                    "resolution",
                    "labels",
                    "components",
                    "fixVersions",
                    "assignee",
                    "reporter",
                    "comment"
                ]
            }

            if next_page_token:
                payload["nextPageToken"] = next_page_token

            response = self.session.post(
                url,
                json=payload,
                timeout=30
            )


            data = response.json()
            print("\n========== JIRA DEBUG ==========")
            # print("HTTP Status:", data.status_code)
            print("JQL:", self.jql)
            print("Response:", data)
            print("Issues:", len(data.get("issues", [])))
            print("Is Last:", data.get("isLast"))
            print("================================\n")
            issues = data.get("issues", [])
            all_issues.extend(issues)

            response.raise_for_status()


            if data.get("isLast", False):
                break

            next_page_token = data.get("nextPageToken")

            if not next_page_token:
                break

        return all_issues
    
