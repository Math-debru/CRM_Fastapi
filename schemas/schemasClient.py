from pydantic import BaseModel, EmailStr, ConfigDict
from typing import Optional

from .schemasInteraction import InteractionRead

class ClientBase(BaseModel):
    name: str
    email: EmailStr
    company: Optional[str] = None

class ClientCreate(ClientBase):
    pass

class ClientRead(ClientBase):
    id: int
    is_active: Optional[bool] = None
    owner_id: Optional[int] = None
    interactions: list[InteractionRead] = []
    
    model_config = ConfigDict(from_attributes=True)