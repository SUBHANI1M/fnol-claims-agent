from pydantic import BaseModel
from typing import Optional
from datetime import date

class FNOLExtractedFields(BaseModel):
    policy_number: Optional[str] = None
    insured_name: Optional[str] = None
    date_of_loss: Optional[date] = None
    claim_type: Optional[str] = None
    estimated_damage_amount: Optional[float] = None
    incident_description: Optional[str] = None
