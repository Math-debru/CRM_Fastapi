from pydantic import BaseModel, ConfigDict, EmailStr, Field
from typing import Optional, List
from datetime import datetime

class UserBase(BaseModel):
    email: EmailStr
    
class UserCreate(UserBase):
    password: str = Field(..., max_length=72)
    
class UserRead(UserBase):
    id: int
    is_active: bool
    
    model_config = ConfigDict(from_attributes=True)
        
class UserStat(BaseModel):
    total_clients: int
    total_interactions: int
    interactions_by_type: dict[str, int]
        
class Token(BaseModel):
    access_token: str
    token_type: str
    
class TokenData(Token):
    email: Optional[str] = None