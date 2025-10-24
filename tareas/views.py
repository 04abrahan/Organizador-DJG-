from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import Tarea

def lista_tareas(request):
    return render(request, 'tareas/index.html')

@csrf_exempt
def api_tareas(request):
    if request.method == 'GET':
        # Obtener todas las tareas
        tareas = list(Tarea.objects.values('id', 'texto', 'completada'))
        return JsonResponse(tareas, safe=False)
    
    elif request.method == 'POST':
        # Crear nueva tarea
        data = json.loads(request.body)
        tarea = Tarea.objects.create(
            texto=data['texto'],
            completada=data.get('completada', False)
        )
        return JsonResponse({'id': tarea.id, 'texto': tarea.texto, 'completada': tarea.completada})
    
    elif request.method == 'DELETE':
        # Eliminar tarea
        data = json.loads(request.body)
        Tarea.objects.filter(id=data['id']).delete()
        return JsonResponse({'status': 'ok'})
    
    elif request.method == 'PUT':
        # Actualizar tarea
        data = json.loads(request.body)
        tarea = Tarea.objects.get(id=data['id'])
        tarea.completada = data['completada']
        tarea.save()
        return JsonResponse({'status': 'ok'})