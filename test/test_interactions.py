def test_create_interaction(auth_client):
    res_c = auth_client.post("/clients", json={"name": "Client Test", "email": "c@t.fr", "company": "Test"})
    client_id = res_c.json()["id"]

    # On utilise 'note' et non 'content'
    payload = {"client_id": client_id, "type": "Appel", "note": "Salut !"}
    response = auth_client.post("/interactions/", json=payload)

    assert response.status_code == 201
    
def test_update_interaction(auth_client):
    res_c = auth_client.post("/clients", json={"name": "Client Test", "email": "c@t.fr"})
    c_id = res_c.json()["id"]
    
    # Création (ici aussi, on utilise 'note')
    res_i = auth_client.post("/interactions/", json={"client_id": c_id, "type": "Email", "note": "Old"})
    inter_id = res_i.json()["id"]

    # Update
    update_payload = {"client_id": c_id, "type": "Email", "note": "New Note"}
    response = auth_client.put(f"/interactions/{inter_id}", json=update_payload)

    assert response.status_code == 200
    assert response.json()["note"] == "New Note"
    
def test_delete_interaction_success(auth_client):
    res_c = auth_client.post("/clients", json={"name": "Client", "email": "del@t.fr"})
    c_id = res_c.json()["id"]

    res_i = auth_client.post("/interactions/", json={"client_id": c_id, "type": "Appel", "note": "Bye"})
    inter_id = res_i.json()["id"]

    response = auth_client.delete(f"/interactions/{inter_id}")
    assert response.status_code == 204