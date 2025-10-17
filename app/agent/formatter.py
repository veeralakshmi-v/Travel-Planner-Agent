from typing import List, Dict
from ..schemas.models import Activity, DayPlan

def format_day(day_idx: int, activities: List[Dict]) -> DayPlan:
    total = sum(a["estimated_cost"] for a in activities)
    act_objs = [Activity(time=a.get("time",""), title=a["title"], description=a.get("description",""), estimated_cost=round(a["estimated_cost"],2)) for a in activities]
    return DayPlan(day=day_idx, activities=act_objs, total_cost=round(total,2))
