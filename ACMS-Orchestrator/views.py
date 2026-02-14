from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import ThreatLog

@csrf_exempt # Deshabilitamos CSRF solo para este endpoint de confianza para permitir reportes externos
def report_incident(request):
    if request.method == 'POST':
        detail = request.POST.get('detail')
        severity = request.POST.get('severity', 'MEDIUM')
        
        # Guardamos en la base de datos SQL
        ThreatLog.objects.create(
            detail=detail,
            severity=severity
        )
        return JsonResponse({"status": "success", "message": "Incidente registrado"}, status=201)
    return JsonResponse({"status": "error", "message": "Método no permitido"}, status=405)