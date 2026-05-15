from pydantic import BaseModel
from typing import List, Dict, Any


class ClaimResponse(BaseModel):
    extractedFields: Dict[str, Any]
    missingFields: List[str]
    recommendedRoute: str
    reasoning: str