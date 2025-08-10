from langchain_text_splitters import RecursiveCharacterTextSplitter
from typing import List


def recursive_chunking(text: str) -> List[str]:
    """
    Splits a long text into smaller, overlapping chunks RecursiveCharacterTextSplitter, used for semantic search.

    Parameters:
    text (str): The input string to be chunked.

    Returns:
    list[str]: A list of chunks, with the size of 1000 charcaters, and 200 character overlap.
    """

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len,
        is_separator_regex=False
    )
    chunks = text_splitter.split_text(text)
    return chunks
