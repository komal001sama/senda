
from llama_parse import LlamaParse
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document
import os


os.environ["OPENAI_API_KEY"] = os.getenv("OPENROUTER_API_KEY")
os.environ["OPENAI_BASE_URL"] = "https://openrouter.ai/api/v1"

VECTORSTORE_PATH = "./data/vectorstore"

def parse_and_store_document(url: str, ticker: str):
    """Download and parse SEC filing, then store in vector DB."""
    parser = LlamaParse(
        api_key=os.getenv("LLAMA_CLOUD_API_KEY"),
        result_type="markdown",
        parsing_instruction=f"Extract financial statements, risk factors, and MD&A for {ticker}."
    )
    documents = parser.load_data(url)
    langchain_docs = [
        Document(
            page_content=doc.text,
            metadata={"source": url, "ticker": ticker}
        )
        for doc in documents
    ]
    
    vectorstore = Chroma.from_documents(
        langchain_docs,
        OpenAIEmbeddings(model="text-embedding-3-small"),
        persist_directory=VECTORSTORE_PATH
    )
    vectorstore.persist()

def retrieve_from_rag(query: str, k: int = 3) -> list:
    """Retrieve relevant snippets from stored filings."""
    try:
        vectorstore = Chroma(
            persist_directory=VECTORSTORE_PATH,
            embedding_function=OpenAIEmbeddings(model="text-embedding-3-small")
        )
        results = vectorstore.similarity_search(query, k=k)
        return [doc.page_content for doc in results]
    except Exception as e:
        return [f"RAG retrieval failed: {str(e)}"]