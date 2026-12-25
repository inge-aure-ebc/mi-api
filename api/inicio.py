"""Página /api/: muestra las rutas que ya tiene tu API."""
import os

from django.urls import re_path
from rest_framework.decorators import api_view
from rest_framework.response import Response


@api_view(['GET'])
def inicio(request):
    from api import urls
    rutas = sorted({str(u.pattern).replace('^', '').replace('$', '') for u in urls.urlpatterns})
    base = request.build_absolute_uri('/api/')
    nombre = os.environ.get('CODESPACE_NAME')
    if nombre:  # En Codespaces, la dirección que sí abre desde fuera
        dominio = os.environ.get('GITHUB_CODESPACES_PORT_FORWARDING_DOMAIN', 'app.github.dev')
        base = f'https://{nombre}-8000.{dominio}/api/'
    if not rutas:
        return Response({'mensaje': 'Tu entorno funciona. Aún no hay rutas: se agregan en api/urls.py (sesión 26).'})
    return Response({'mensaje': 'Tu API está funcionando', 'rutas': [base + r for r in rutas]})


urlpatterns = [re_path(r'^$', inicio)]
