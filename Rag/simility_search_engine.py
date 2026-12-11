from langchain_huggingface import HuggingFaceEmbeddings


from vectorstore import get_qdrant_client, COLLECTION_NAME
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

TOP_K = 5


# Load embedding model
embedder = HuggingFaceEmbeddings(
    model_name=MODEL_NAME,
    model_kwargs={"device": "cpu"},
    encode_kwargs={"normalize_embeddings": True}
)


def search_hr_policy(question):

    # Convert question into vector
    query_vector = embedder.embed_query(question)

    # Connect to existing Qdrant database
    client = get_qdrant_client()

    try:
        # Search similar documents
        results = client.query_points(
            collection_name=COLLECTION_NAME,
            query=query_vector,
            limit=TOP_K,
            with_payload=True
        ).points

        print("\nUser Question:", question)
        print("\nRelevant HR Policy Documents:\n")

        if not results:
            print("No relevant documents found.")
            return []

        for index, result in enumerate(results):

            payload = result.payload or {}
            metadata = payload.get("metadata", {})

            print(f"\nResult {index + 1}")
            print("Similarity Score:", round(result.score, 4))

            print("Document:", metadata.get("source", "Unknown"))
            print("Page:", metadata.get("page", "Unknown"))

            print("Content:")
            print(payload.get("page_content", "No content found"))

            print("-" * 60)

        return results

    finally:
        client.close()


if __name__ == "__main__":

    question = "How many annual leaves can an employee take?"

    search_hr_policy(question)