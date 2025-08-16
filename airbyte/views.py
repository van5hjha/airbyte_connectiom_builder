from rest_framework.decorators import api_view
from rest_framework.views import APIView
from rest_framework.response import Response
from airbyte_client.client import airbyte_get, airbyte_post
from airbyte_client.connectors import create_source, create_destination
from rest_framework import status
from airbyte_client.static import default_dest

@api_view(["GET"])
def health_check(request):
    try:
        res = airbyte_get("/workspaces",public=True)
        return Response({"status" : "ok", "data" : res})
    except Exception as e:
        return Response({"status" : "Error", "detail" : str(e)})

class ConnectorsAPI(APIView):
    def post(self,request):
        try:
            source_config = request.data.get("source_config")
            source_name = request.data.get("source_name")
            source_id = request.data.get("source_id")
            if not source_config:
                return Response({"Error":"source_config is required"}, status=status.HTTP_400_BAD_REQUEST)
            user_dest = request.data.get("destination")

            destination = user_dest if user_dest else default_dest
        

            source = create_source(
                name=source_name,
                config=source_config,
                source_def_id=source_id
            )
            
            destination = create_destination(
                name=destination["name"],
                config=destination["config"],
                dest_def_id=destination["dest_def_id"]
            )

            return Response(
                {"status": "ok", "source": source, "destination": destination},
                status=status.HTTP_201_CREATED
            )
        except Exception as e:
            return Response({"status": "error", "detail": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
        
    def get(self, request):
        try:
            connector_type = request.query_params.get("type")
            search_name = request.query_params.get("name")  # optional filter by name

            if connector_type not in ("source", "destination"):
                return Response({"Error": "Invalid type provided"}, status=status.HTTP_400_BAD_REQUEST)

            if connector_type == "source":
                data = airbyte_post("/source_definitions/list",{})
                items = data.get("sourceDefinitions", [])
                id_field = "sourceDefinitionId"
            else:
                data = airbyte_post("/destination_definitions/list",{})
                items = data.get("destinationDefinitions", [])
                id_field = "destinationDefinitionId"

            if search_name:
                items = [item for item in items if search_name.lower() == item.get("name", "").lower()]

            return Response({
                "status": "ok",
                "count": len(items),
                "results": [{"name": item["name"], "id": item[id_field]} for item in items],
            })

        except Exception as e:
            return Response(
                {"Error": "Something went wrong", "error": str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )




class ConnectorSyncAPI(APIView):
    def post(self, request, connection_id):
        try:
            res = airbyte_post("/connections/sync", {"connectionId": connection_id})
            job_id = res.get("job", {}).get("id")
            return Response({
                "status": "ok",
                "message": "Sync triggered",
                "jobId": job_id
            }, status=status.HTTP_202_ACCEPTED)
        except Exception as e:
            return Response({"status": "error", "detail": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class JobStatusAPI(APIView):
    def get(self, request, job_id):
        try:
            res = airbyte_post("/jobs/get", {"id": int(job_id)})
            status_text = res.get("job", {}).get("status")
            return Response({
                "status": "ok",
                "jobStatus": status_text,
                "jobInfo": res
            })
        except Exception as e:
            return Response({"status": "error", "detail": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class ConnectorDeleteAPI(APIView):
    def delete(self, request, connection_id):
        try:
            # Step 1: Get connection details
            conn = airbyte_post("/connections/get", {"connectionId": connection_id})
            source_id = conn.get("sourceId")
            destination_id = conn.get("destinationId")

            # Step 2: Delete connection
            airbyte_post("/connections/delete", {"connectionId": connection_id})

            # Step 3: Delete source
            if source_id:
                airbyte_post("/sources/delete", {"sourceId": source_id})

            # Step 4: Delete destination
            if destination_id:
                airbyte_post("/destinations/delete", {"destinationId": destination_id})

            return Response({"status": "ok", "message": "Connector fully deleted"})
        except Exception as e:
            return Response({"status": "error", "detail": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
