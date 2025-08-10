import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse

from query_generation import retrieve_and_generate
from pydantic_models import SearchResponse


# FastAPI Application
app = FastAPI(
    title="Document Processing Backend",
    description="Text extraction.",
    version="1.0.0",
)


@app.get('/query/', response_model=SearchResponse)
async def query_texts(query: str, limit:int = 3):
    """Searches for relevant document chunks in Qdrant database for the query"""
    if not query:
        raise HTTPException(status_code=400, detail="Query cannot be empty.")
    
    result = retrieve_and_generate(query)
    return result

