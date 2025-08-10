
from qdrant_client import QdrantClient, models
from sentence_transformers import SentenceTransformer

import sys

from pydantic_models import SearchResult, SearchResponse
from text_extraction import pdf_extraction
from text_splitter import recursive_chunking


EMBEDDING_MODEL = "all-MiniLM-L6-v2"

QDRANT_HOST = "localhost"
QDRANT_PORT = 6333
COLLECTION_NAME = "Document Chunks"


qdrant_client = QdrantClient(host=QDRANT_HOST, port=QDRANT_PORT)

path = "B:/environments/VectorPulse/Include/InformationRetrievalSystem/2022 Q3 AAPL.pdf"
full_text = pdf_extraction(path)
chunks = recursive_chunking(full_text)


# Create or verify vector collection for the text extraction
try:
    qdrant_client.recreate_collection(
        collection_name = COLLECTION_NAME,
        vectors_config=models.VectorParams(size=384, distance=models.Distance.COSINE))
    print(f"Qdrant collection '{COLLECTION_NAME}' recreated.")
except Exception as e:
    print(f"Qdrant collection could not be created: {e}.")



# Load the embedding model
try:
    embedding_model = SentenceTransformer(EMBEDDING_MODEL)
    print(f"Embedding model '{EMBEDDING_MODEL}' loaded.")
except Exception as e:
    print(f"Failed to load the model '{EMBEDDING_MODEL}':\n {e}")
    sys.exit(1)


# Creating and uploading pointStruct for each chunk to the text Collection
points = [
    models.PointStruct(
        id=i,
        vector=embedding_model.encode(chunk).tolist(),
        payload={"text":chunk}
    )
    for i, chunk in enumerate(chunks)
]

qdrant_client.upload_points(
    collection_name= COLLECTION_NAME,
    points=points
)


def retrieve_and_generate(query):
    """
    This function performs vector search for the user query and generated a response.
    Parameters:
    query(str): The user query to be processed.

    Returns:
    (str):A formatted string containing the list of SearchResult, with the priority order based on the semantically matched score
    """

    query_vector = embedding_model.encode(query).tolist()
    results = qdrant_client.search(
        collection_name=COLLECTION_NAME,
        query_vector=query_vector,
        limit=3
    )

    # building the context of query
    context = " ".join([txt.payload["text"] for txt in results])

    prompt = f"Using the following context, answer the query.\nContext: {context}\nQuery: {query}"
    response = []
    for hit in results:
        response.append(
            SearchResult(
                chunk_id=str(hit.id),
                text=hit.payload.get("text", ""),
                score=hit.score
            )
        )

    return SearchResponse(
        query = query,
        results=response
    )


