
from abc import ABC, abstractmethod
from typing import Dict, List

class BaseResearchAgent(ABC):
    sector: str

    @abstractmethod
    def execute_full_research(self, plan: Dict) -> str:
        """Execute the full research workflow and return a report."""
        pass