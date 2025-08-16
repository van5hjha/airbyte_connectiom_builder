import os
import requests
from airbyte_client.auth import get_token
from dotenv import load_dotenv
from airbyte_client.auth import API_BASE_PRIVATE, API_BASE_PUBLIC
load_dotenv()  # Load EMAIL and PASSWORD from .env

tok = get_token()
def airbyte_get(path, public=False):
    BASE_URL = API_BASE_PRIVATE if not public else API_BASE_PUBLIC
    r = requests.get(f"{BASE_URL}{path}", headers={"Authorization": f"Bearer {tok}"}, timeout=30)
    r.raise_for_status()
    return r.json() 
def airbyte_post(path,payload, public=False):
    BASE_URL = API_BASE_PRIVATE if not public else API_BASE_PUBLIC
    r=requests.post(url=f"{BASE_URL}{path}",headers={"Authorization": f"Bearer {tok}"},json=payload, timeout=20)
    r.raise_for_status()
    return r.json()

if __name__ == "__main__": 
    print(airbyte_post("/source_definitions/list",{}))
