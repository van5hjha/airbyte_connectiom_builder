from rest_framework.decorators import api_view
from rest_framework.response import Response
from airbyte_client.client import airbyte_get

@api_view(["GET"])
def health_check(request):
    try:
        res = airbyte_get("/workspaces")
        return Response({"status" : "ok", "data" : res})
    except Exception as e:
        return Response({"status" : "Error", "detail" : str(e)})

@api_view(["POST"])
def create_connectors(request):
    try:
        source_config = {
            "url": "https://api.openweathermap.org/data/2.5/weather?q=London&appid=YOUR_API_KEY",
            "http_method": "GET",
            "request_interval": 3600  # 1 hour
        }
        
        destination_config = {
            "bucket_name": "your-s3-bucket",
            "access_key_id": "YOUR_AWS_KEY",
            "secret_access_key": "YOUR_AWS_SECRET",
            "region": "us-east-1",
            "format": {
                "format_type": "JSON"
            }
        }

        source = create_source(
            name="Weather API Source",
            config=source_config,
            source_def_id="PUT-YOUR-SOURCE-DEFINITION-ID"
        )
        
        destination = create_destination(
            name="S3 Destination",
            config=destination_config,
            dest_def_id="PUT-YOUR-DEST-DEFINITION-ID"
        )

        return Response(
            {"status": "ok", "source": source, "destination": destination},
            status=status.HTTP_201_CREATED
        )
    except Exception as e:
        return Response({"status": "error", "detail": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)