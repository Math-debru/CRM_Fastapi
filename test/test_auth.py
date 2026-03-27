def test_register_success(client):
    payload = {
        "email":"new_user@test.fr",
        "password":"password123"
    }
    
    response = client.post("/auth/register", json=payload)
    
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "new_user@test.fr"
    assert "id" in data
    
def test_register_duplicate_email(client):
    payload = {
        "email":"new_user@test.fr",
        "password":"passwordABC"
    }
    
    client.post("/auth/register", json=payload)
    
    response = client.post("/auth/register", json=payload)
    
    assert response.status_code == 400
    assert response.json()["detail"] == "Email déjà enregistré"
    
def test_login_wrong_password(client):
    bad_playload = {
        "username":"inconnue@test.fr",
        "password":"wrong_password123"
    }
    
    response = client.post("/auth/login", data=bad_playload)
    
    assert response.status_code == 401
    assert response.json()["detail"] == "Email ou mot de passe incorrect"
    
def test_success_login(client):    
    register_payload = {"email": "login_test@test.fr", "password": "password123"}
    client.post("/auth/register", json=register_payload)
    
    login_data = {"username": "login_test@test.fr", "password": "password123"}
    response = client.post("/auth/login", data=login_data)
    
    assert response.status_code == 200
    assert "access_token" in response.json()
    