# file: app.py
from flask import Flask, jsonify, request

app = Flask(__name__)

# Simulasi database di dalam memori
tasks = [
    {"id": 1, "title": "Belajar Pytest", "status": "Pending"},
    {"id": 2, "title": "Setup CI/CD", "status": "Pending"}
]

@app.route("/tasks", methods=["GET"])
def get_tasks():
    # Mengambil semua daftar tugas
    return jsonify(tasks=tasks)

@app.route("/tasks", methods=["POST"])
def create_task():
    # Menambahkan tugas baru
    data = request.get_json()
    
    # Validasi input sederhana
    if not data or "title" not in data:
        return jsonify(error="Title is required"), 400
        
    new_task = {
        "id": len(tasks) + 1,
        "title": data["title"],
        "status": "Pending"
    }
    tasks.append(new_task)
    return jsonify(new_task), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)