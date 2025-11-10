from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict
from core.types.incident import IncidentStatus, IncidentSource


class IncidentBase(BaseModel):
    description: str = Field(
        min_length=1,
        max_length=4000,
    )
    source: IncidentSource
    status: IncidentStatus = IncidentStatus.open


class IncidentCreate(IncidentBase):
    pass


class IncidentRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    description: str
    source: IncidentSource
    status: IncidentStatus
    created_at: datetime


class IncidentUpdate(BaseModel):
    status: IncidentStatus
