from django.urls import path
from .views import report_incident

urlpatterns = [
    path('api/report/', report_incident, name='report_incident'),
]