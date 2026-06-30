import requests
import os
from dotenv import load_dotenv

load_dotenv()

URL_BASE = "https://reqres.in/api"

HEADERS = {
    "X-api-key": os.getenv("API_KEY"),
    "Content-Type": "application/json"
}

def get_user(user_id):
    return requests.get(f"{URL_BASE}/users/{user_id}", headers=HEADERS)
    

def get_all_users():
    return requests.get(f"{URL_BASE}/users", headers=HEADERS)

def post_user(name, job):
    data = {
        "name": name,
        "job": job
    }
    return requests.post(f"{URL_BASE}/users", headers=HEADERS, json=data)

def put_user(name, job, user_id):
    data = {
        "name": name,
        "job": job
    }
    return requests.put(f"{URL_BASE}/users/{user_id}", headers=HEADERS, json=data)
  

def delete_user(user_id):
    return requests.delete(f"{URL_BASE}/users/{user_id}", headers=HEADERS)
    