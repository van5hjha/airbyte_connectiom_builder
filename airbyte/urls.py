from django.urls import path
from .views import (
    health_check,
    ConnectorsAPI,
    ConnectorSyncAPI,
    JobStatusAPI,
    ConnectorDeleteAPI
)

urlpatterns = [
    path("health/", health_check, name="health-check"),
    path("connectors/", ConnectorsAPI.as_view(), name="connectors"),
    path("connectors/<uuid:connection_id>/sync/", ConnectorSyncAPI.as_view(), name="connector-sync"),
    path("jobs/<int:job_id>/status/", JobStatusAPI.as_view(), name="job-status"),
    path("connectors/<uuid:connection_id>/", ConnectorDeleteAPI.as_view(), name="connector-delete"),
]