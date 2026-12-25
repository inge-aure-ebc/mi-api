from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from proyecto.conexion import leer


class Command(BaseCommand):
    help = 'Crea o actualiza el administrador con los datos de conexion.env'

    def handle(self, *args, **options):
        datos = leer()
        Usuario = get_user_model()
        usuario, _ = Usuario.objects.get_or_create(username=datos.get('ADMIN_USUARIO') or 'admin')
        usuario.is_staff = usuario.is_superuser = True
        usuario.set_password(datos['ADMIN_CLAVE'])
        usuario.save()
