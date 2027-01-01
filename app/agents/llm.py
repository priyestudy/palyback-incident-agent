
import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

llm = ChatOpenAI(
    model=os.getenv("OPENAI_MODEL", "prism-ml/bonsai-27b"),
    base_url=os.getenv(
        "OPENAI_API_BASE",
        "http://127.0.0.1:1234/v1"
    ),
    api_key=os.getenv("OPENAI_API_KEY", "lm-studio"),
    temperature=0
)
