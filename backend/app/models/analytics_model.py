from pydantic import BaseModel ,  ConfigDict
from typing import Optional
from datetime import datetime

class AnalyticsModel(BaseModel):
    user_email: str
    item_id: Optional[str] = None

    cost: float
    wear_count: int
    cost_per_wear: float
    eco_score: float

    created_at: datetime = datetime.utcnow()

    
    model_config = ConfigDict(from_attributes=True)
