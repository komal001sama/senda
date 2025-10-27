
from sec_api import QueryApi
import os

SEC_API_KEY = os.getenv("SEC_API_KEY")  

def fetch_10k_filings(ticker: str, years: int = 2) -> list:
    """
    Get URLs of latest 10-K filings for a ticker.
    Uses sec-api (free tier available).
    """
    try:
        queryApi = QueryApi(api_key=SEC_API_KEY or "free")
        query = {
            "query": f'ticker:{ticker} AND formType:"10-K"',
            "from": "0",
            "size": str(years),
            "sort": [{"filedAt": {"order": "desc"}}]
        }
        filings = queryApi.get_filings(query)
        return [f["linkToFilingDetails"] for f in filings.get("filings", [])]
    except Exception as e:
        return []