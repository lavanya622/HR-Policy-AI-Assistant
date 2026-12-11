
import json
from pathlib import Path

from qdrant_client import QdrantClient, models


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = (
    PROJECT_ROOT / "Data" / "embedded_data"
    / "hr_policy_embeddings.json"
)

DB_PATH = PROJECT_ROOT / "Rag" / "qdrant_db"

COLLECTION_NAME = "hr_policy"


def store_vectors():

    # Load existing embeddings
    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        chunks = json.load(file)

    if not chunks:
        print("No embeddings found!")
        return

    # Connect to Qdrant
    client = QdrantClient(path=str(DB_PATH))

    # Create collection
    if not client.collection_exists(COLLECTION_NAME):

        client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=models.VectorParams(
                size=len(chunks[0]["embedding"]),
                distance=models.Distance.COSINE
            )
        )

    # Prepare points
    points = []

    for index, chunk in enumerate(chunks):

        points.append(
            models.PointStruct(
                id=index,
                vector=chunk["embedding"],
                payload={
                    "page_content": chunk["page_content"],
                    "metadata": chunk["metadata"]
                }
            )
        )

    # Store vectors
    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points
    )

    print("Vectors stored successfully!")
    print("Total vectors:", len(points))
    print("Collection:", COLLECTION_NAME)

    client.close()


if __name__ == "__main__":
    store_vectors()
