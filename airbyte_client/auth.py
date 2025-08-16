import os, time, requests
from dotenv import load_dotenv
load_dotenv()
API_BASE_PRIVATE = os.environ.get("API_BASE_PRIVATE")
API_BASE_PUBLIC = os.environ.get("API_BASE_PUBLIC")
CLIENT_ID = os.environ.get("AIRBYTE_CLIENT_ID")
CLIENT_SECRET = os.environ.get("AIRBYTE_CLIENT_SECRET")

_token = {"value": None, "exp": 0}

def _get_fresh_token():
    r = requests.post(
        f"{API_BASE_PUBLIC}/applications/token",
        json={"client_id": CLIENT_ID, "client_secret": CLIENT_SECRET},
        headers={"accept": "application/json", "content-type": "application/json"},
        timeout=15,
    )
    r.raise_for_status()
    data = r.json()
    # token TTL ~3 minutes; refresh slightly early
    _token["value"] = data["access_token"]
    _token["exp"] = time.time() + 150
    return _token["value"]

def get_token():
    if not _token["value"] or time.time() > _token["exp"]:
        return _get_fresh_token()
    print(_token["value"])
    return _token["value"]
