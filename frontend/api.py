import requests

BASE_URL = "http://127.0.0.1:8000"


def chat(question: str):
    response = requests.post(
        f"{BASE_URL}/chat",
        params={"question": question},
    )
    return response.json()


def upload(file):
    response = requests.post(
        f"{BASE_URL}/upload",
        files={"file": file},
    )
    return response.json()


def history():
    return requests.get(f"{BASE_URL}/history").json()


def documents():
    return requests.get(f"{BASE_URL}/documents").json()


def clear_history():
    return requests.delete(f"{BASE_URL}/history").json()
