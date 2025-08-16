from django.urls import path
from .views import health_check, ConnectorsAPI
urlpatterns=[
    path("health/",health_check, name="health_check"),
    path("connectors/create",ConnectorsAPI.as_view())
]