
from vectorstore import get_qdrant_client

client = get_qdrant_client()

print("Connected to Qdrant!")

print("\nAvailable Collections:")

collections = client.get_collections()

for collection in collections.collections:
    print(collection.name)

client.close()
