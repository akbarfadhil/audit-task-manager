# file: locustfile.py
from locust import HttpUser, task, between

class TaskManagerUser(HttpUser):
    # User simulasi akan menunggu 1 sampai 3 detik sebelum melakukan aksi lagi
    wait_time = between(1, 3)

    @task(2)
    def view_tasks(self):
        # Menyinkronkan robot untuk melihat daftar task (GET)
        self.client.get("/tasks")

    @task(1)
    def add_task(self):
        # Menyinkronkan robot untuk membuat task baru (POST)
        self.client.post("/tasks", json={"title": "Task dari Robot Locust"})