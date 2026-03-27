import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from fastapi.testclient import TestClient

# Adapter les imports selon votre structure
from main import app
from database import Base, get_db

SQLALCHEMY_DATABASE_URL = "sqlite:///./test_db.sqlite"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@pytest.fixture
def db_session():
    """Crée les tables avant chaque test et les supprime après."""
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)

@pytest.fixture
def client(db_session):
    """Override la dépendance get_db pour utiliser la session de test."""
    def override_get_db():
        try:
            yield db_session
        finally:
            db_session.close()
    
    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()
    
@pytest.fixture
def auth_client(client):
    """Crée un utilisateur et retourne un client authentifié."""
    user_data = {"email": "test@example.com", "password": "password123"}
    client.post("/auth/register", json=user_data)
    
    login_res = client.post("/auth/login", data={"username": "test@example.com", "password": "password123"})
    token = login_res.json()["access_token"]
    
    # On ajoute le token par défaut à toutes les requêtes de ce client
    client.headers.update({"Authorization": f"Bearer {token}"})
    return client