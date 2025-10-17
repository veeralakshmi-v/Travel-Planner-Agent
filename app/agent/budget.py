from typing import Dict

def allocate_budget(total_budget: float, days: int) -> Dict[str, float]:
    """
    Very simple allocation logic:
    - transport: 20%
    - lodging: 40%
    - food: 25%
    - misc: 15%
    Then per-day lodging and food computed.
    """
    transport = round(total_budget * 0.20, 2)
    lodging = round(total_budget * 0.40, 2)
    food = round(total_budget * 0.25, 2)
    misc = round(total_budget * 0.15, 2)
    per_night = round(lodging / max(days, 1), 2)
    per_day_food = round(food / max(days, 1), 2)
    return {
        "transport": transport,
        "lodging_total": lodging,
        "lodging_per_night": per_night,
        "food_total": food,
        "food_per_day": per_day_food,
        "misc": misc
    }
