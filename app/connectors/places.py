from typing import List, Dict, Any
import asyncio

async def get_attractions(destination: str, limit: int = 8) -> List[Dict[str,Any]]:
    await asyncio.sleep(0.1)
    # static sample attractions; swap with Google Places/TripAdvisor API results
    attractions = [
        {"name": "City Museum", "duration_hrs": 2, "cost": 100},
        {"name": "Historic Fort", "duration_hrs": 3, "cost": 50},
        {"name": "Botanical Garden", "duration_hrs": 1.5, "cost": 20},
        {"name": "Local Market", "duration_hrs": 2, "cost": 0},
        {"name": "River Walk", "duration_hrs": 1, "cost": 0},
        {"name": "Science Center", "duration_hrs": 2.5, "cost": 150}
    ]
    return attractions[:limit]
