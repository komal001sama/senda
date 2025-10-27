
from typing import TypedDict, List, Dict, Any
from langgraph.graph import StateGraph, END
from tools.web_search import web_search
from tools.financial_data import get_stock_data
from tools.sec_filings import fetch_10k_filings
from tools.document_loader import retrieve_from_rag
import re
import json
import yfinance as yf
from typing import List, Dict
from utils.llm_client import call_deepseek

class ResearchState(TypedDict):
    query: str
    plan: str
    findings: List[Dict[str, Any]]  
    next_queries: List[str]
    step_count: int
    visited_queries: set  

def initial_exploration(state: ResearchState) -> Dict[str, Any]:
    """Step 1: Broad search to understand landscape"""
    results = web_search(state["query"], max_results=5)
    findings = [{"source": "web", "data": results, "query_used": state["query"]}]
    next_queries = _generate_follow_ups(state["query"], results)
    return {
        "findings": findings,
        "next_queries": next_queries,
        "step_count": 1,
        "visited_queries": {state["query"]}
    }

def iterative_deepening(state: ResearchState) -> Dict[str, Any]:
    """Steps 2+: Dynamic, adaptive research based on findings"""
    if not state["next_queries"] or state["step_count"] >= 20:
        return {"next_queries": []}

    current_query = state["next_queries"].pop(0)
    if current_query in state["visited_queries"]:
        return state  

    
    web_results = web_search(current_query, max_results=4)
   
    new_findings = [{"source": "web", "data": web_results, "query_used": current_query}]

    
    tickers = _extract_tickers(current_query, web_results)
    for ticker in tickers:
        try:
            stock_data = get_stock_data(ticker)
            new_findings.append({"source": "financial_api", "data": stock_data, "query_used": f"Financials for {ticker}"})
        except Exception as e:
            new_findings.append({"source": "error", "data": f"Failed to fetch {ticker}: {str(e)}"})

    
    if any(kw in current_query.lower() for kw in ["10-k", "annual report", "filing"]):
        rag_results = retrieve_from_rag(current_query)
        if rag_results:
            new_findings.append({"source": "rag", "data": rag_results, "query_used": current_query})

    
    follow_ups = _generate_follow_ups(current_query, web_results)
    filtered_follow_ups = [q for q in follow_ups if q not in state["visited_queries"]]

    return {
        "findings": state["findings"] + new_findings,
        "next_queries": state["next_queries"] + filtered_follow_ups,
        "step_count": state["step_count"] + 1,
        "visited_queries": state["visited_queries"] | {current_query}
    }

def _generate_follow_ups(original_query: str, results: List[Dict]) -> List[str]:
    """Simulate intelligent follow-up generation (in real system, use LLM)"""
    
    follow_ups = []
    text = " ".join([r.get("content", "") for r in results])
    
    if "AI" in original_query or "artificial intelligence" in text.lower():
        follow_ups.append(f"{original_query} AI adoption trends")
    if "revenue" in original_query.lower():
        follow_ups.append(f"{original_query} growth rate analysis")
    if "pharma" in original_query.lower() or "drug" in text.lower():
        follow_ups.append(f"{original_query} FDA approval pipeline")
    if "IT services" in original_query or "Infosys" in text or "TCS" in text:
        follow_ups.append(f"{original_query} offshore vs cloud revenue mix")
    
    return follow_ups[:2]  

def _extract_tickers(query: str, results: List[Dict]) -> List[str]:
    text = query + " " + " ".join(r.get("content", "") for r in results)
    
    prompt = f"""
    You are a financial expert. Extract ONLY publicly traded companies from the text.
    - For **Indian-headquartered** IT/Pharma companies, use **NSE ticker with .NS** (e.g., Infosys ? INFY.NS).
    - For **non-Indian companies** (e.g., Accenture, IBM, Capgemini), use their **primary exchange ticker** (e.g., ACN, IBM, CAP.PA).
    - **Do NOT assign .NS to non-Indian companies**, even if they operate in India.
    - If unsure of headquarters, skip the company.
    - Return ONLY: [{{"ticker": "SYMBOL"}}]

    Text: "{text[:2500]}"
    """
    
    try:
        resp = call_deepseek([{"role": "user", "content": prompt}], temperature=0.0)
        candidates = json.loads(resp)
        tickers = []
        for item in candidates:
            ticker = item.get("ticker", "").strip().upper()
            if ticker and _is_valid_ticker(ticker):
                tickers.append(ticker)
        return tickers
    except:
        return []

def _is_valid_ticker(ticker: str, expected_country: str = None) -> bool:
    try:
        info = yf.Ticker(ticker).info
        if info.get("regularMarketPrice") is None:
            return False
        if expected_country:
            country = info.get("country", "").lower()
            return country == expected_country.lower()
        return True
    except:
        return False



def build_research_graph():
    workflow = StateGraph(ResearchState)
    workflow.add_node("initial", initial_exploration)
    workflow.add_node("iterate", iterative_deepening)
    workflow.set_entry_point("initial")
    workflow.add_edge("initial", "iterate")
    workflow.add_conditional_edges(
        "iterate",
        lambda s: "iterate" if s["next_queries"] and s["step_count"] < 20 else END
    )
    return workflow.compile()

def run_research_graph(plan: Dict[str, Any]) -> List[Dict[str, Any]]:
    """
    Execute the full deep research loop.
    Returns: List of all findings collected during research.
    """
    graph = build_research_graph()
    initial_state = {
        "query": plan["query"],
        "plan": plan.get("plan_markdown", ""),
        "findings": [],
        "next_queries": [],
        "step_count": 0,
        "visited_queries": set()
    }
    final_state = graph.invoke(initial_state)
    print(f"? Completed {final_state['step_count']} research steps.")
    return final_state["findings"]