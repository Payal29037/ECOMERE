from pydantic import BaseModel, Field
from typing import Optional

class Weights(BaseModel):
    carbon: float = Field(0.30, ge=0, le=1)
    welfare: float = Field(0.30, ge=0, le=1)
    equity: float = Field(0.25, ge=0, le=1)
    access: float = Field(0.15, ge=0, le=1)
    cost_penalty: float = Field(0.20, ge=0, le=1)

class ScenarioRequest(BaseModel):
    budget_lakh: float = Field(10, gt=0, le=100000)
    weights: Weights = Weights()
    selected_location_id: Optional[str] = None
