
from .base_agent import BaseResearchAgent
from research_engine.research_graph import run_research_graph
from research_engine.synthesis import synthesize_report
from typing import Dict, List

class ITResearchAgent(BaseResearchAgent):
    sector = "IT"

    def execute_full_research(self, plan: Dict) -> str:
        print("?? IT Sector Agent: Starting deep research...")
        findings = run_research_graph(plan)
        #Saving fingings in embeding after retreive based on query(RAG)
        report = synthesize_report(findings, sector="IT")
        return report