from pydantic import BaseModel
from typing import List, Optional

class SearchResult(BaseModel):
    """
    Represents a single result
    Attributes:
        chunk_id(str): Unique identifier for the text chunk retrieved, in this case incremental indexes for each chunk.
        text(str): Actual content of the chunk.
        score(float): Relevance score indicates how well the chunk matches the query.
    """
    chunk_id: str
    text: str
    score: float
    metadata: Optional[dict] = None


class SearchResponse(BaseModel):
    """
    Used to structure the output of the search API, allowing the users to access both the query and result.
    """
    query: str
    results: List[SearchResult]

