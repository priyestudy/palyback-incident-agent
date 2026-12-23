#This class communicates with the model and returns its analysis.
#  It does not decide the workflow or access the vector database.

import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()


class LLMService:

    def __init__(self):

        self.llm = ChatOpenAI(
            model=os.getenv("CHAT_MODEL"),
            base_url=os.getenv("LM_STUDIO_BASE_URL"),
            api_key=os.getenv("LM_STUDIO_API_KEY"),
            temperature=0
        )

    def investigate(
        self,
        incident: str,
        historical_context: str
    ):

        prompt = f"""
        You are an OTT playback incident investigation assistant.

        Analyse the reported incident using the supplied
        historical incidents.

        Report:
        1. Incident category: FE, CDN, MANIFEST or API.
        2. Potential root cause.
        3. Evidence supporting the hypothesis.
        4. Relevant historical incidents.
        5. Recommended investigation steps.

        If evidence is insufficient, explicitly say so.
        Do not claim that a historical root cause is proven
        for the current incident.

        CURRENT INCIDENT:
        {incident}

        HISTORICAL CONTEXT:
        {historical_context}
        """

        response = self.llm.invoke(prompt)

        return response.content