from pydantic import BaseModel
from typing import List, Dict, Any, Optional

class PlanRequest(BaseModel):
    destination: str
    days: int
    budget: float              # currency units (e.g. INR)
    preferences: Optional[Dict[str, Any]] = None

class Activity(BaseModel):
    time: str
    title: str
    description: str
    estimated_cost: float

class DayPlan(BaseModel):
    day: int
    activities: List[Activity]
    total_cost: float

class PlanResponse(BaseModel):
    destination: str
    days: int
    total_budget: float
    total_estimated_cost: float
    breakdown: Dict[str, float]   # e.g., transport, lodging, food, misc
    itinerary: List[DayPlan]
    notes: Optional[str]
