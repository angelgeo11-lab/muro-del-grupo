import json

from django.http import JsonResponse
from django.shortcuts import get_object_or_404, render
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from .models import Recado
from .validaciones import recado_valido

def inicio(request):
    return render(request, "index.html")
def como_diccionario(recado):
    return {
        "id": recado.id,
        "autor": recado.autor,
        "texto": recado.texto,
        "avatar": recado.avatar,
        "likes": recado.likes,
    }
@csrf_exempt
def lista(request):
    if request.method == "POST":
        datos = json.loads(request.body)
        autor = datos.get("autor", "").strip()
        texto = datos.get("texto", "")
        if not autor or not recado_valido(texto):
            return JsonResponse({"error": "Recado no válido"}, status=400)
        recado = Recado.objects.create(
           autor=autor[:50],
           texto=texto.strip(),
           avatar=datos.get("avatar", "pikachu").strip().lower()[:30] or "pikachu",
        )
        return JsonResponse(como_diccionario(recado), status=201)
    recados = [como_diccionario(r) for r in Recado.objects.all()]
    return JsonResponse(recados, safe=False)
@csrf_exempt
@require_POST
def like(request, id):
    recado = get_object_or_404(Recado, id=id)
    recado.likes += 1
    recado.save()
    return JsonResponse(como_diccionario(recado))
