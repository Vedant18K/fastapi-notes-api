# def test_create_note(client):
#     response = client.post("/notes/" , json={ "title": "Testing Note","content": "This note was created from testing."})
#     assert response.status_code == 200
#     assert response.json()["title"] == "Testing Note"
    
def test_get_all_notes(client):
    response = client.get("/notes/")
    assert response.status_code == 200
    assert isinstance(response.json(),list)
    
def test_update_note(client , create_note):
    note_id = create_note["id"]
    response = client.put(f"/notes/{note_id}", json={ "title": "Updated Note","content": "Updated Content"})
    
    assert response.status_code == 200
    assert response.json()["title"] == "Updated Note"
    
def test_delete_note(client,create_note):
    note_id = create_note["id"]
    response = client.delete(f"notes/{note_id}")

    assert response.status_code == 200
    assert response.json()["message"] == "Note deleted"