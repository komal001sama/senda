
from .base_agent import BaseResearchAgent
from research_engine.research_graph import run_research_graph
from research_engine.synthesis import synthesize_report
from typing import Dict

class PharmaResearchAgent(BaseResearchAgent):
    sector = "Pharma"

    def execute_full_research(self, plan: Dict) -> str:
        print("?? Pharma Sector Agent: Starting deep research...")
        findings = run_research_graph(plan)
        report = synthesize_report(findings, sector="Pharma")
        return report