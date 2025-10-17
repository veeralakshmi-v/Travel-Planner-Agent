from typing import List, Dict, Any
import asyncio
from ..connectors import flights, hotels, places
from .budget import allocate_budget
from .formatter import format_day
from datetime import datetime, timedelta
import random

class TravelPlanner:
    def __init__(self):
        pass

    async def plan_trip(self, destination: str, days: int, budget: float, preferences: Dict[str, Any]) -> Dict[str, Any]:
        """
        High-level flow:
        1. allocate budget
        2. call connectors to fetch sample transport/hotels/places
        3. pick best options within allocated budgets (simple heuristics)
        4. build day-by-day itinerary
        """
        # 1. Budget allocation
        allocation = allocate_budget(budget, days)

        # 2. Search mock flights/hotels/places (replace with real data)
        # For origin, we assume user's city could be in preferences, else "LocalCity"
        origin = preferences.get("origin", "LocalCity")
        # Dates (sample: start today)
        start_date = datetime.now().date()
        end_date = start_date + timedelta(days=days-1)

        # parallel fetch
        results = await asyncio.gather(
            flights.search_flights(origin, destination, str(start_date), str(end_date), max_price=allocation["transport"]),
            hotels.search_hotels(destination, str(start_date), str(end_date), max_price_per_night=allocation["lodging_per_night"]),
            places.get_attractions(destination, limit=10)
        )
        flights_res, hotels_res, places_res = results

        # Choose flight (cheapest within transport)
        chosen_flight = min(flights_res, key=lambda f: f["price"]) if flights_res else None
        flight_cost = chosen_flight["price"] if chosen_flight else 0

        # Choose hotel (cheapest acceptable)
        chosen_hotel = min(hotels_res, key=lambda h: h["price_per_night"]) if hotels_res else None
        per_night = chosen_hotel["price_per_night"] if chosen_hotel else allocation["lodging_per_night"]
        total_hotel_cost = per_night * max(days-1, 1)  # nights = days-1 often, but keep simple
        total_hotel_cost = round(total_hotel_cost, 2)

        # Food budget
        per_day_food = allocation["food_per_day"]

        # Build day-by-day itinerary
        itinerary = []
        attractions = places_res or []
        attr_idx = 0
        for day in range(1, days + 1):
            activities = []
            # Morning: breakfast + local sightseeing
            activities.append({
                "time": "08:00",
                "title": "Breakfast",
                "description": "Start the day with local breakfast.",
                "estimated_cost": round(per_day_food * 0.25, 2)
            })
            # Add 1-2 attractions per day
            for i in range(2):
                if attr_idx < len(attractions):
                    a = attractions[attr_idx]
                    activities.append({
                        "time": f"{10 + i}:00",
                        "title": f"Visit {a['name']}",
                        "description": f"Spend about {a['duration_hrs']} hrs. Entrance cost approx {a['cost']}",
                        "estimated_cost": a['cost']
                    })
                    attr_idx += 1
                else:
                    # fill with market walk or rest
                    activities.append({
                        "time": f"{10 + i}:00",
                        "title": "Explore local market / free activity",
                        "description": "Leisurely explore local streets and markets.",
                        "estimated_cost": 0
                    })

            # Lunch
            activities.append({
                "time": "13:00",
                "title": "Lunch",
                "description": "Local cuisine lunch.",
                "estimated_cost": round(per_day_food * 0.4, 2)
            })

            # Afternoon / Evening: optional event or second attraction
            activities.append({
                "time": "16:00",
                "title": "Leisure / Optional activity",
                "description": "Optional museum or café visit.",
                "estimated_cost": round(per_day_food * 0.35, 2)
            })

            # If first day include flight/hotel check-in
            if day == 1:
                activities.insert(0, {
                    "time": "06:00",
                    "title": "Travel to destination (flight/train)",
                    "description": f"Booked: {chosen_flight['provider'] if chosen_flight else 'N/A'}",
                    "estimated_cost": round(flight_cost, 2) if flight_cost else 0
                })
                activities.append({
                    "time": "20:00",
                    "title": "Check-in to hotel",
                    "description": f"{chosen_hotel['name'] if chosen_hotel else 'Selected Hotel'}",
                    "estimated_cost": round(per_night, 2)
                })
            else:
                # nightly accommodation cost
                activities.append({
                    "time": "20:00",
                    "title": "Hotel stay",
                    "description": f"Night at {chosen_hotel['name'] if chosen_hotel else 'Hotel'}",
                    "estimated_cost": round(per_night, 2)
                })

            itinerary.append(format_day(day, activities))

        # compute totals
        total_estimated = sum(day.total_cost for day in itinerary)
        # ensure flight counted only once (we added in day1 already)
        breakdown = {
            "transport": round(allocation["transport"], 2),
            "lodging": round(total_hotel_cost, 2),
            "food": round(allocation["food_total"], 2),
            "misc": round(allocation["misc"], 2)
        }

        response = {
            "destination": destination,
            "days": days,
            "total_budget": budget,
            "total_estimated_cost": round(total_estimated, 2),
            "breakdown": breakdown,
            "itinerary": [d.dict() for d in itinerary],
            "notes": "This is an auto-generated plan. Replace mock connectors with real APIs for accurate pricing and availability."
        }
        return response
