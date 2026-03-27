from pydantic import BaseModel, ConfigDict
from datetime import datetime

class InteractionBase(BaseModel):
    type: str
    note: str

class InteractionCreate(InteractionBase):
    client_id: int

class InteractionRead(InteractionBase):
    id: int
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)
