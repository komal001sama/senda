
from typing import Dict
from utils.llm_client import call_deepseek

def generate_research_plan(query: str, sector: str) -> Dict:
    """
    Generates a detailed research plan using DeepSeek API.
    """
    system_prompt = f"""
You are a senior financial research strategist specializing in the {sector} sector.
Create a comprehensive, step-by-step research plan for the following user query.

Your plan must include these sections:
1. **Aspects to Investigate**: Break the query into key research dimensions.
2. **Sources & Tools**: Specify which data sources will be used (e.g., Tavily web search, SEC filings via RAG, yfinance API).
3. **Research Scope & Depth**: Estimate number of steps (5-20+), iterative loops, and depth.
4. **Expected Output Structure**: Describe the final report format.

Be specific, realistic, and transparent. Do NOT execute research-only plan.
""".strip()

    user_message = f"User Query: '{query}'"

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_message}
    ]

    
    plan_text ="""


Here is a comprehensive, step-by-step research plan to compare the financial health of major IT services companies.

### **1. Aspects to Investigate**

The analysis will be broken down into the following key financial dimensions:

*   **A. Profitability & Efficiency**
    *   **Key Metrics:** Net Profit Margin, Operating Margin (EBIT Margin), Return on Equity (ROE), Return on Assets (ROA).
    *   **Focus:** Assess core earnings power and how efficiently management uses company assets and equity.

*   **B. Liquidity & Short-Term Solvency**
    *   **Key Metrics:** Current Ratio, Quick Ratio, Operating Cash Flow Ratio.
    *   **Focus:** Determine the company's ability to meet its short-term obligations without raising external capital.

*   **C. Leverage & Long-Term Solvency**
    *   **Key Metrics:** Debt-to-Equity Ratio, Debt-to-EBITDA, Interest Coverage Ratio.
    *   **Focus:** Evaluate the company's reliance on debt financing and its ability to service long-term debt.

*   **D. Growth & Market Performance**
    *   **Key Metrics:** Revenue Growth (YoY), Net Income Growth, Earnings Per Share (EPS) Growth.
    *   **Focus:** Understand historical growth trajectories and market expectations.

*   **E. Cash Flow Strength**
    *   **Key Metrics:** Free Cash Flow (FCF), FCF Yield, Operating Cash Flow Growth.
    *   **Focus:** Analyze the company's ability to generate cash, which is crucial for dividends, buybacks, and investments.

*   **F. Valuation & Market Perception**
    *   **Key Metrics:** Price-to-Earnings (P/E) Ratio, Price-to-Book (P/B) Ratio, Enterprise Value to EBITDA (EV/EBITDA).
    *   **Focus:** Gauge how the market is pricing these companies relative to their earnings and assets.

*   **G. Qualitative & Contextual Factors**
    *   **Key Areas:** Major client dependencies, geographic revenue concentration, significant legal/regulatory risks, recent M&A activity, and management commentary on future outlook.

### **2. Sources & Tools**

A multi-source approach will be used to ensure data accuracy and depth:

*   **Financial Data APIs (for standardized metrics):**
    *   **yfinance API / Alpha Vantage:** For primary sourcing of historical stock prices, market capitalization, and fundamental financial data (income statement, balance sheet, cash flow) for the last 3-5 years.
*   **Regulatory Filings (for granular detail and context):**
    *   **SEC EDGAR Database (via RAG):** To perform Retrieval-Augmented Generation on 10-K and 10-Q filings. This will be used to extract management discussion (MD&A), footnote disclosures, segment reporting, and details on debt covenants.
*   **Web Search & News Aggregation (for qualitative context):**
    *   **Tavily Web Search:** To gather recent news, analyst reports, industry analyses, and commentary on specific risks, strategic shifts, and market sentiment for each company.
*   **Industry Benchmarks:**
    *   **Web Search & Financial Databases:** To identify industry-average ratios for the IT Services sector for a more meaningful comparison.

### **3. Research Scope & Depth**

This is a **multi-step, iterative research process** estimated at **15-18 core steps**, with potential for deeper dives on specific findings.

**Phase 1: Scoping & Data Collection (Steps 1-5)**
1.  **Define "Major IT Services Companies":** Finalize a peer group (e.g., Accenture, Infosys, TCS, Cognizant, Wipro, Capgemini, DXC Technology, IBM's Global Business Services segment).
2.  **Data Extraction:** Use `yfinance`/`Alpha Vantage` to pull 3-5 years of standardized financial data for all identified metrics for each company.
3.  **Data Validation:** Cross-check key figures (e.g., Total Debt, EBITDA) from API data against the most recent 10-K for 2-3 companies to ensure consistency.
4.  **Industry Benchmarking:** Conduct a web search to find current industry average ratios for profitability, leverage, and valuation.
5.  **Context Gathering:** Initiate a Tavily search for recent major news (last 6-12 months) for each company (e.g., "Accenture earnings miss," "Infosys management outlook," "TCS large contract win").

**Phase 2: Quantitative Analysis & Calculation (Steps 6-10)**
6.  **Ratio Calculation:** Systematically calculate all financial ratios from Section 1 for each company for the most recent annual period and the last trailing twelve months (TTM), if available.
7.  **Trend Analysis:** Calculate and chart key growth metrics (Revenue, EPS, FCF) over the 3-5 year period to identify trends.
8.  **Peer Ranking:** Create a scoring table or heat map to rank companies against each other within each metric category (e.g., Rank 1-8 for Profitability Margins).
9.  **Benchmark Comparison:** Compare each company's ratios against the identified industry averages.
10. **Initial Flagging:** Identify outliers (both positive and negative) in areas like exceptionally high debt, collapsing margins, or surging cash flow.

**Phase 3: Qualitative Deep Dive & Synthesis (Steps 11-15)**
11. **SEC Filings Deep Dive (RAG):** For companies flagged with high leverage, query their 10-Ks for debt maturity schedules and interest coverage details. For companies with low growth, query the MD&A for management's explanation.
12. **News & Analyst Synthesis:** Use Tavily to perform targeted searches on the reasons behind the flagged outliers (e.g., "DXC Technology restructuring," "Cognizant growth strategy").
13. **Cash Flow Analysis:** Perform a detailed review of the Cash Flow Statements for companies with strong/weak FCF to understand the drivers (e.g., heavy CapEx vs. working capital changes).
14. **Holistic Assessment:** Synthesize quantitative rankings with qualitative findings to form a cohesive narrative for each company's financial health.
15. **Final Review & Gap Check:** Ensure all planned companies and metrics have been addressed and that the conclusions are supported by the data.

**Phase 4: Reporting (Steps 16-18)**
16. **Structure Final Output:** Compile all findings into the pre-defined output structure.
17. **Draft Content:** Write the executive summary, detailed analysis, and conclusions.
18. **Finalize with Visuals:** Integrate charts and the summary table into the final report.

### **4. Expected Output Structure**

The final deliverable will be a structured report with the following sections:

*   **Executive Summary:** A high-level overview ranking the companies by overall financial health, highlighting the top performers and those with significant risks.
*   **Methodology:** A brief description of the companies analyzed, the time period, data sources, and key metrics used.
*   **Comparative Analysis (The Core of the Report):**
    *   A **summary table/spreadsheet** displaying all calculated ratios for each company, with color-coding for easy visualization (e.g., green for strong, red for weak).
    *   **Dedicated subsections** for each Aspect (Profitability, Liquidity, etc.), containing:
        *   A ranked list or bar chart of companies for that metric.
        *   Narrative analysis explaining the rankings and highlighting key outliers.
        *   Integration of qualitative context (from SEC filings and news) to explain the "why" behind the numbers.
*   **Company-Specific Snapshots:** A one-paragraph summary for each company, synthesizing its strengths, weaknesses, and overall financial standing.
*   **Conclusion & Key Takeaways:** A final summary of the overall health of the sector and the most critical differentiators among the major players.
*   **Appendix:** Links to primary data sources (SEC filings, data API queries) for transparency.



    """


    return {
        "query": query,
        "sector": sector,
        "plan_markdown": plan_text,
        "raw_response": plan_text
    }