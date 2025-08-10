# VectorPulse: PDF Information Retrieval System

VectorPulse is a Python-based application designed to extract, process, and retrieve information from PDF documents. 

-----

### Key Features

* ** Text ana Table extraction from pdf
* ** Integrated Optical Character Recognition to ensure the texts from images are also included during search operatioin
* ** RecursiveCharacterTextSplitter for coverting the text into manageable chunks
* ** Vector embedding using `all-MiniLM-L6-v2` to convert text into vector embedding
* ** Vector database to store the vectore embeddings
* ** FastAPI for providing a query interface for users.

-----
    ```


### Installation

1.  **Clone the repository:**

2.  **Install the required Python packages:**
    ```bash: 
    pip install -r requirements.txt
    ```
-----

### Usage

1.  ** Add the PDF file you want to process into the project directory or update the `path` to point to your file. 
2.  ** Run QdrantQdrant. It can be run via Docker:docker run -p 6333:6333 qdrant/qdrant or you could download and run the standalone executable.

3.  **Start the FastAPI server:**
    ```bash:
    uvicorn main:app --reload
    ```
    This will start a local server, typically at `http://127.0.0.1:8000`.

4.  **Query the API:**
    Query requests can be sent using GET requests from the `/query/` endpoint.

    **Example:**
    ```
    http://127.0.0.1:8000/query/?query=What was the change in inrealized gaind on derivative instruments?
    ```
    Get request can also be sent from terminal using the curl command 
    **Example:**

    ```
    curl -X GET "http://127.0.0.1:8000/?query=What+was+the+change+in+unrealized+gains+on+derivative+instruments+net%3F" -H "accept: application/json"
    ```

    The API will respond with a JSON object containing the query and a list of `SearchResult` objects, each with a `chunk_id`, the `text` of the chunk, and its similarity `score`.

-----

### Project Structure

```
vectorpulse/
├── main.py                    # Main script to run FastAPI
├── query_generation.py        # Querying script to process PDF and generate results
├── text_extraction.py         # Handles PDF text and image extraction with OCR
├── text_splitter.py           # Contains the recursive chunking logic
├── pydantic_models.py         # Pydantic models for API request/response validation
├── document.pdf               # Example PDF to be processed
├── requirements.txt           # Python dependencies
└── README.md                  # This README file
```
