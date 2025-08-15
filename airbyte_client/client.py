from .auth import get_token, API_BASE
import requests

tok = get_token()
def airbyte_get(path):
    r = requests.get(f"{API_BASE}{path}", headers={"authorization": f"Bearer {tok}"}, timeout=30)
    r.raise_for_status()
    return r.json()

def airbyte_post(path,payload):
    r=requests.post(url=f"{API_BASE}{path}",headers={"Authorization": f"Bearer {tok}"},json={payload}, timeout=20)
    r.raise_for_status()
    return r.json()

if __name__ == "__main__":
    print(airbyte_get("/sources"))