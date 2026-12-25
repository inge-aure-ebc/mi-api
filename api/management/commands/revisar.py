import inspect

from django.core.management import call_command
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = 'Revisa tus archivos de la carpeta api, aunque todavía no tengas rutas'

    def handle(self, *args, **options):
        from rest_framework.serializers import Serializer

        from api import admin, serializers, urls, views  # noqa: F401
        for clase in vars(serializers).values():
            if inspect.isclass(clase) and issubclass(clase, Serializer) and clase.__module__ == serializers.__name__:
                clase().fields  # Marca error si un campo no existe en el modelo
        call_command('check')
