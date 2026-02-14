# backend/audit/models.py
from django.db import models

class ThreatLog(models.Model):
    timestamp = models.DateTimeField(auto_now_add=True)
    agent_type = models.CharField(max_length=50, default="C++ Sniffer")
    detail = models.TextField()
    severity = models.CharField(max_length=20)
    resolved = models.BooleanField(default=False)

    class Meta:
        db_table = 'security_threat_vault' # Tabla SQL personalizada