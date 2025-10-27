
import os
from typing import List, Dict, Any
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document

EMBEDDING_MODEL = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

def get_vectorstore(sector: str):
    """Get or create a Chroma vectorstore for a sector."""
    persist_dir = f"./data/vectorstore/{sector.lower()}_research"
    os.makedirs(persist_dir, exist_ok=True)
    return Chroma(
        persist_directory=persist_dir,
        embedding_function=EMBEDDING_MODEL
    )

def save_findings_to_vectorstore(findings: List[Dict[str, Any]], sector: str, query: str):
    """Convert findings to documents and store in vector DB."""
    vectorstore = get_vectorstore(sector)
    

    for i, finding in enumerate(findings):
        source = finding.get("source", "unknown")
        query_used = finding.get("query_used", "unknown")
        data = finding.get("data", "")
        
        if isinstance(data, list):
            content = "\n".join([str(item) for item in data])
        elif isinstance(data, dict):
            content = str(data)
        else:
            content = str(data)
        
        doc = Document(
            page_content=f"Research Query: {query}\nSub-query: {query_used}\nSource: {source}\nContent: {content}",
            metadata={
                "sector": sector,
                "source_type": source,
                "original_query": query,
                "sub_query": query_used,
                "finding_index": i
            }
        )
        vectorstore.add_documents([doc])
    
    vectorstore.persist()
    print(f"✅ Saved {len(findings)} findings to {sector} vectorstore.")