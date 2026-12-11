from qdrant_client import QdrantClient

COLLECTION_NAME = "hr_policy"

def get_qdrant_client():
    client = QdrantClient(
        path="./qdrant_db"
    )
    return client