
from utils.llm_client import call_deepseek
from typing import List, Dict, Any

def synthesize_report(
    findings: List[Dict[str, Any]], 
    sector: str = "General",
    past_context: str = ""  
) -> str:

    """
    Synthesize raw research findings into a clean, structured markdown report.
    Optionally include relevant past research via RAG.
    """
    
    findings_text = ""
    for f in findings:
        source = f["source"]
        query = f.get("query_used", "Unknown")
        data = f["data"]
        
        if source == "web":
            if isinstance(data, list):
                snippets = "\n".join([f"- [{item.get('url', '')}] {item.get('content', '')[:200]}..." for item in data])
            else:
                snippets = str(data)
            findings_text += f"## Web Search: {query}\n{snippets}\n\n"
        elif source == "financial_api":
            rev = data.get('revenue')
            ebitda = data.get('ebitda')
            price = data.get('price')
            findings_text += (
                f"## Financial Data: {query}\n"
                f"- Revenue: ${rev:,.0f}" if isinstance(rev, (int, float)) and rev != 'N/A' else "- Revenue: N/A\n"
                f"- EBITDA: ${ebitda:,.0f}" if isinstance(ebitda, (int, float)) and ebitda != 'N/A' else "- EBITDA: N/A\n"
                f"- Price: ${price}" if price else "- Price: N/A\n\n"
            )
        elif source == "rag":
            content = str(data)[:500] if isinstance(data, str) else str(data)[:500]
            findings_text += f"## Document Insight (from filings): {query}\n{content}...\n\n"
        else:
            findings_text += f"## {source.title()}: {query}\n{str(data)[:500]}...\n\n"

    # Build system prompt with optional past context
    system_prompt = f"""
You are a senior financial analyst specializing in the {sector} sector.
Your task is to synthesize the following research findings into a professional, structured markdown report.

{"### Relevant Insights from Past Research\n" + past_context + "\n" if past_context else ""}

### Current Research Findings
{findings_text}

### Requirements
- Start with an **Executive Summary**
- Organize by **theme** (not by source type)
- Include **comparative tables** if multiple companies are mentioned
- Highlight **trends, risks, and opportunities**
- Never invent numbers — use **only the data provided above**
- Cite sources implicitly (e.g., "According to recent filings..." or "Market data indicates...")
- Output **ONLY the report in markdown** — no disclaimers, no meta-comments
- Use proper spacing, aligned tables, and clear section headings
"""

    messages = [
        {"role": "system", "content": system_prompt.strip()},
        {"role": "user", "content": "Generate the report."}
    ]

    report = call_deepseek(messages, temperature=0.3, max_tokens=4000)
    return report