import os
from airbyte_client.client import airbyte_post
WORKSPACE_ID = os.environ.get("WORKSPACE_ID")

def create_source(name:str, config:dict, source_def_id: str):
    payload = {
        "name" : name,
        "workspaceId" : WORKSPACE_ID,
        "sourceDefinitionId" : source_def_id,
        "connectionConfiguration" : config
    }
    return airbyte_post("/sources/create",payload)


def create_destination(name:str,config:dict,dest_def_id:str):
    payload = {
        "name":name,
        "workspaceId":WORKSPACE_ID,
        "destinationDefinitionId":dest_def_id,
        "connectionConfiguration":config
    }
    return airbyte_post("/destinations/create",payload)
