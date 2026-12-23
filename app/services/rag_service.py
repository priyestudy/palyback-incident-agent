# This class has three responsibilities:
# 1. Connect to Chroma.
# 2. Insert historical incidents into the vector database.
# 3. Retrieve similar incidents.

import os

from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document

load_dotenv()

class RAGService:

    def __init__(self):
        
        self.embeddings = OpenAIEmbeddings(
            model=os.getenv("EMBEDDING_MODEL"),
            base_url=os.getenv("LM_STUDIO_BASE_URL"),
            api_key=os.getenv("LM_STUDIO_API_KEY"),
            check_embedding_ctx_length=False,
            tiktoken_enabled=False
        )

        self.vector_store = Chroma(
            collection_name=os.getenv(
                "CHROMA_COLLECTION",
                "playback_incidents"
            ),
            embedding_function=self.embeddings,
            persist_directory=os.getenv(
                "CHROMA_PATH",
                "./data/chroma_db"
            )
        )

    def add_documents(self, documents: list[Document]):

        existing_count = self.vector_store._collection.count()

        if existing_count > 0:
            print("RAG collection already contains data.")
            return

        self.vector_store.add_documents(documents)

        print(f"Inserted {len(documents)} documents into Chroma.")

    def retrieve_similar_incidents(
        self,
        query: str,
        k: int = 3
    ):

        results = self.vector_store.similarity_search(
            query=query,
            k=k
        )

        return results