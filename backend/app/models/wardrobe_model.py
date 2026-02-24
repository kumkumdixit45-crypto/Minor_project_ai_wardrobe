from pydantic import BaseModel , ConfigDict
from typing import Optional, List
from datetime import datetime

class WardrobeItemModel(BaseModel):
    id: Optional[str] = None
    user_email: str

    category: str            # shirt, jeans, dress
    color: str
    fabric: Optional[str] = None
    season: Optional[str] = None  # summer, winter, all
    occasion: Optional[List[str]] = []  # casual, formal

    image_url: Optional[str] = None

    cost: Optional[float] = 0.0
    wear_count: Optional[int] = 0

    created_at: datetime = datetime.utcnow()

    
    model_config = ConfigDict(from_attributes=True)
