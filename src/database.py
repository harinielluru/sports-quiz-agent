import json
import chromadb
from chromadb.utils import embedding_functions
from src.config import CHROMA_PATH, COLLECTION_NAME, DATA_PATH

# Create Chroma client
client = chromadb.PersistentClient(path=CHROMA_PATH)

# Default embedding model
embedding_function = embedding_functions.DefaultEmbeddingFunction()

# Create collection
collection = client.get_or_create_collection(
    name=COLLECTION_NAME,
    embedding_function=embedding_function
)


def load_data():
    with open(DATA_PATH, "r", encoding="utf-8") as file:
        data = json.load(file)

    if collection.count() == 0:
        for index, item in enumerate(data):
            collection.add(
                ids=[str(index)],
                documents=[item["fact"]],
                metadatas=[{"sport": item["sport"]}]
            )
        print("✅ Data loaded into ChromaDB")
    else:
        print("✅ ChromaDB already contains data")


def search_sport(sport, n_results=5):
    results = collection.query(
        query_texts=[sport],
        n_results=n_results
    )

    return results["documents"][0]


if __name__ == "__main__":
    load_data()

    print("\nTesting Retrieval\n")

    docs = search_sport("Football")

    for doc in docs:
        print("-", doc)