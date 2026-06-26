# file: test_app.py
import pytest
from app import app, tasks

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

# 1. Test menampilkan semua task (GET /tasks)
def test_get_all_tasks(client):
    response = client.get('/tasks')
    assert response.status_code == 200
    data = response.get_json()
    assert "tasks" in data
    assert len(data["tasks"]) == len(tasks)

# 2. Test sukses membuat task baru (POST /tasks)
def test_create_task_success(client):
    response = client.post('/tasks', json={"title": "Mengerjakan Tugas Audit"})
    assert response.status_code == 201
    data = response.get_json()
    assert data["title"] == "Mengerjakan Tugas Audit"
    assert data["status"] == "Pending"

# 3. Test gagal membuat task karena title kosong (POST /tasks)
def test_create_task_missing_title(client):
    response = client.post('/tasks', json={})
    assert response.status_code == 400
    data = response.get_json()
    assert data["error"] == "Title is required"

# 4. Test validasi tipe data content type harus JSON
def test_create_task_invalid_json(client):
    response = client.post('/tasks', data="Bukan JSON")
    assert response.status_code == 415

# 5. Test memastikan task yang baru dibuat benar-benar masuk ke list
def test_task_is_persisted(client):
    response = client.get('/tasks')
    data = response.get_json()
    # Memastikan minimal ada task yang ditambahkan dari test sebelumnya
    assert len(data["tasks"]) >= 2