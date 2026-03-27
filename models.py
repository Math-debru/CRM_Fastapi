from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from database import Base
from datetime import datetime, timezone

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    is_active = Column(Boolean, default=True)
    
    clients = relationship("Client", back_populates="owner")
    
class Client(Base):
    __tablename__ = "clients"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    email = Column(String, index=True, unique=True)
    company = Column(String, nullable=True)
    is_active = Column(Boolean, default=True)
    
    owner_id = Column(Integer, ForeignKey("users.id"))
    owner = relationship("User", back_populates="clients")
    
    interactions = relationship("Interaction", back_populates="client", cascade="all, delete-orphan")
    
class Interaction(Base):
    __tablename__ = "interactions"
    
    id = Column(Integer, primary_key=True, index=True)
    type = Column(String)
    note = Column(String)
    created_at = Column(DateTime, default=lambda : datetime.now(timezone.utc))
    
    client_id = Column(Integer, ForeignKey("clients.id"))
    client = relationship("Client", back_populates="interactions")
    