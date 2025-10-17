from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from app.schemas.models import PlanRequest, PlanResponse
from .agent.planner import TravelPlanner

app = FastAPI(title="Travel Planner Agent")

templates = Jinja2Templates(directory="app/templates")

# simple homepage
@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/api/plan", response_model=PlanResponse)
async def plan_trip(req: PlanRequest):
    planner = TravelPlanner()
    plan = await planner.plan_trip(
        destination=req.destination,
        days=req.days,
        budget=req.budget,
        preferences=req.preferences or {}
    )
    return JSONResponse(content=plan)

# health
@app.get("/health")
async def health():
    return {"status": "ok"}
