
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import json


from utils.sector_classifier import classify_sector
from research_engine.research_planner import generate_research_plan
from agents.it_agent import ITResearchAgent
from agents.pharma_agent import PharmaResearchAgent

app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class QueryRequest(BaseModel):
    query: str

class PlanResponse(BaseModel):
    plan_markdown: str
    sector: str

class ApprovalRequest(BaseModel):
    approved: bool


current_state = {
    "query": "",
    "plan": None,
    "sector": ""
}

@app.post("/analyze", response_model=PlanResponse)
async def analyze_query(request: QueryRequest):
    query = request.query
    sector = classify_sector(query)
    if sector == "Other":
        raise HTTPException(status_code=400, detail="I specialize in IT and Pharma financial research. Please refine your query.")

    plan = generate_research_plan(query, sector)
    current_state.update({
        "query": query,
        "plan": plan,
        "sector": sector
    })
    return PlanResponse(plan_markdown=plan["plan_markdown"], sector=sector)

@app.post("/execute")
async def execute_research(request: ApprovalRequest):
    if not request.approved:
        return {"status": "cancelled"}
    
    if not current_state["plan"]:
        raise HTTPException(status_code=400, detail="No active research plan")

    sector = current_state["sector"]
    agent = ITResearchAgent() if sector == "IT" else PharmaResearchAgent()
    
    try:
        report = agent.execute_full_research(current_state["plan"])
        return {"status": "completed", "report": report}
    except Exception as e:
        return {"status": "error", "message": str(e)}