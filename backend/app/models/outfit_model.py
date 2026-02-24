from pydantic import BaseModel , ConfigDict
from typing import List, Optional

class OutfitModel(BaseModel):
    items: List[str]               # e.g. ["White Shirt", "Blue Jeans"]
    score: float                   # compatibility score
    explanation: List[str]         # why this outfit
    occasion: Optional[str] = None
    weather: Optional[str] = None

    
    model_config = ConfigDict(from_attributes=True)
