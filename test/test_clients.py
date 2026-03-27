def test_create_client_success(client):
    
    user_data = {"email": "boss@test.fr", "password": "password123"}
    client.post("/auth/register", json=user_data)
    
    login_response = client.post("/auth/login", data={"username": "boss@test.fr", "password": "password123"})
    token = login_response.json()["access_token"]
    
    headers = {"Authorization": f"Bearer {token}"}
    
    client_payload = {
        "name": "Jean Client",
        "email": "jean@client.fr",
        "company": "Ma Super Entreprise"
    }
    
    response = client.post("/clients", json=client_payload, headers=headers)
    
    assert response.status_code == 201
    assert response.json()["name"] == "Jean Client"
    assert response.json()["owner_id"] is not None 
    
def test_update_client(client):
    # 1. ARRANGE : Créer l'user, se connecter, et créer un client
    user_data = {"email": "update@test.fr", "password": "password123"}
    client.post("/auth/register", json=user_data)
    login_res = client.post("/auth/login", data={"username": "update@test.fr", "password": "password123"})
    token = login_res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Créer le client initial
    initial_client = {"name": "Ancien Nom", "email": "ancien@test.fr", "company": "Old Co"}
    create_res = client.post("/clients", json=initial_client, headers=headers)
    client_id = create_res.json()["id"]

    # 2. ACT : Mettre à jour le client
    updated_data = {"name": "Nouveau Nom", "email": "nouveau@test.fr", "company": "New Co"}
    response = client.put(f"/clients/{client_id}", json=updated_data, headers=headers)

    # 3. ASSERT
    assert response.status_code == 200
    assert response.json()["name"] == "Nouveau Nom"
    assert response.json()["email"] == "nouveau@test.fr"
    
def test_delete_client(client):
    # 1. ARRANGE : Créer l'user et son client
    user_data = {"email": "delete@test.fr", "password": "password123"}
    client.post("/auth/register", json=user_data)
    login_res = client.post("/auth/login", data={"username": "delete@test.fr", "password": "password123"})
    token = login_res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    create_res = client.post("/clients", json={"name": "A Supprimer", "email": "del@test.fr"}, headers=headers)
    client_id = create_res.json()["id"]

    # 2. ACT : Supprimer le client
    response = client.delete(f"/clients/{client_id}", headers=headers)

    # 3. ASSERT
    assert response.status_code == 204
    
    # Vérification bonus : si je tente de le récupèrer, ça doit faire 404
    check_response = client.get(f"/clients/{client_id}", headers=headers)
    assert check_response.status_code == 404
    
def test_delete_other_user_client(client):
    # 1. ARRANGE : User A crée un client
    client.post("/auth/register", json={"email": "userA@test.fr", "password": "pwd"})
    loginA = client.post("/auth/login", data={"username": "userA@test.fr", "password": "pwd"})
    tokenA = loginA.json()["access_token"]
    
    res = client.post("/clients", json={"name": "Client de A", "email": "a@test.fr"}, headers={"Authorization": f"Bearer {tokenA}"})
    client_id_of_A = res.json()["id"]

    # 2. ARRANGE : User B se connecte
    client.post("/auth/register", json={"email": "userB@test.fr", "password": "pwd"})
    loginB = client.post("/auth/login", data={"username": "userB@test.fr", "password": "pwd"})
    tokenB = loginB.json()["access_token"]

    # 3. ACT : User B essaie de supprimer le client de User A
    response = client.delete(f"/clients/{client_id_of_A}", headers={"Authorization": f"Bearer {tokenB}"})

    # 4. ASSERT : Ça doit être 404 (car le client n'appartient pas à B)
    assert response.status_code == 404