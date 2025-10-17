from typing import List, Dict, Any
import random, asyncio

async def search_hotels(destination: str, checkin: str, checkout: str, max_price_per_night: float = None) -> List[Dict[str,Any]]:
    await asyncio.sleep(0.1)
    hotels = [
        {"name": "Comfort Stay", "price_per_night": round(random.uniform(800, 2000), 2), "rating": 4.1},
        {"name": "Budget Inn", "price_per_night": round(random.uniform(400, 900), 2), "rating": 3.6},
        {"name": "Nice Suites", "price_per_night": round(random.uniform(1200, 3000), 2), "rating": 4.6},
    ]
    if max_price_per_night:
        hotels = [h for h in hotels if h["price_per_night"] <= max_price_per_night]
    return hotels
