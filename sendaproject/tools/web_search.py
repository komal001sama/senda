
import os
from tavily import TavilyClient


TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
if not TAVILY_API_KEY:
    raise ValueError("TAVILY_API_KEY not set in environment")

tavily = TavilyClient(api_key=TAVILY_API_KEY)

def web_search(query: str, max_results: int = 5) -> list:
    """
    Perform advanced web search using Tavily.
    Returns list of {url, content} dicts.
    """
    try:
        response = tavily.search(
            query=query,
            search_depth="advanced",  
            max_results=max_results,
            include_raw_content=False
        )
        return [
            {"url": result["url"], "content": result["content"]}
            for result in response["results"]
        ]
    except Exception as e:
        return [{"url": "", "content": f"Web search failed: {str(e)}"}]