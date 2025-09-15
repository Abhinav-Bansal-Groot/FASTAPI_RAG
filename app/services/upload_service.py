import os
from app.infrastructure.document_loader import load_document, load_and_split_url
from app.infrastructure.embeddings import EmbeddingService
from app.infrastructure.qdrant_repository import QdrantRepository

class UploadService:
    def __init__(self, qdrant: QdrantRepository, embedder: EmbeddingService):
        self.qdrant = qdrant
        self.embedder = embedder

    def upload_file(self, file_path: str, collection_name: str):
        # Load and split
        docs = load_document(file_path)

        # Embed
        vectors = self.embedder.embed_documents([doc.page_content for doc in docs])

        # Store in Qdrant
        self.qdrant.upsert_documents(collection_name, docs, vectors)
        return {"message": f"✅ {len(docs)} chunks stored in {collection_name}"}

    def upload_url(self, url: str, collection_name: str):
        docs = load_and_split_url(url)
        vectors = self.embedder.embed_documents([doc.page_content for doc in docs])
        self.qdrant.upsert_documents(collection_name, docs, vectors)
        return {"message": f"✅ {len(docs)} chunks stored in {collection_name} from {url}"}
