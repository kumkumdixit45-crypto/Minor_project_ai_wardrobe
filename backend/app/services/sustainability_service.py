from app.ai_engine.sustainability_scoring import (
    calculate_cost_per_wear,
    calculate_eco_score
)
from app.models.analytics_model import AnalyticsModel

# Temporary in-memory analytics store
_ANALYTICS_DB = []

def generate_sustainability_report(data: dict):
    cost = data.get("cost", 0)
    wears = data.get("wear_count", 0)

    cpw = calculate_cost_per_wear(cost, wears)
    eco = calculate_eco_score(cpw)

    analytics = AnalyticsModel(
        user_email=data.get("user_email"),
        item_id=data.get("item_id"),
        cost=cost,
        wear_count=wears,
        cost_per_wear=cpw,
        eco_score=eco
    )

    _ANALYTICS_DB.append(analytics.dict())

    return analytics.dict()

def get_user_analytics(email: str):
    return [
        record for record in _ANALYTICS_DB
        if record["user_email"] == email
    ]
