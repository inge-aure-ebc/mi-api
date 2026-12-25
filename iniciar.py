"""Aplica tus cambios y enciende tu API. Se ejecuta con Ctrl + Shift + B (Mac: Cmd + Shift + B)."""
import os
import secrets
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path

BASE = Path(__file__).resolve().parent
ENV = BASE / 'conexion.env'
CLAVE = BASE / 'mi_clave.env'
SECRETA = BASE / '.clave_secreta.env'
PID = Path('/tmp/mi_api.pid')
os.chdir(BASE)


def aviso(titulo, *pasos):
    print('\n' + '=' * 62 + f'\n  {titulo}\n' + '=' * 62)
    for p in pasos:
        print('  ' + p)
    print()


def preparar_archivos():
    from proyecto.conexion import leer
    if not ENV.exists():
        shutil.copy(BASE / 'conexion.env.ejemplo', ENV)
    if not leer().get('ADMIN_CLAVE'):
        CLAVE.write_text('# Tu usuario y contraseña para Postman y para el panel. No los compartas.\n'
                         f'ADMIN_USUARIO=admin\nADMIN_CLAVE={secrets.token_urlsafe(9)}\n', encoding='utf-8')
    if not leer().get('CLAVE_SECRETA'):
        SECRETA.write_text(f'CLAVE_SECRETA={secrets.token_urlsafe(48)}\n', encoding='utf-8')


def probar_conexion():
    from pymongo import MongoClient
    from pymongo.errors import ConfigurationError, InvalidURI, OperationFailure, PyMongoError
    from proyecto.conexion import direccion, leer
    datos = leer()
    if not datos.get('MONGODB_URI'):
        aviso('Falta un paso: conectar tu base de datos',
              '1. Abre el archivo conexion.env (lista de la izquierda).',
              '2. Pega la dirección de Atlas y escribe la contraseña.',
              '3. Presiona Ctrl + Shift + B (en Mac, Cmd + Shift + B).',
              '', 'Para las sesiones 3 a 18 puedes ignorar este mensaje.')
        return None
    if not datos['MONGODB_URI'].startswith(('mongodb+srv://', 'mongodb://')):
        aviso('La dirección de Atlas no está completa',
              'Cópiala otra vez en Atlas: Clusters > Connect > Drivers and Client Libraries.',
              'Debe empezar con mongodb+srv:// y va en un solo renglón.')
        return False
    if '<' in datos['MONGODB_URI'] and not datos.get('MONGODB_PASSWORD'):
        aviso('Falta la contraseña', 'Escríbela en conexion.env, después de MONGODB_PASSWORD=')
        return False
    try:
        MongoClient(direccion(datos), serverSelectionTimeoutMS=10000).admin.command('ping')
        return True
    except OperationFailure:
        aviso('El usuario o la contraseña no coinciden',
              'Es la contraseña del usuario de la base de datos, no la de tu correo.',
              'Si no la guardaste, crea otra en Atlas:',
              'Database Users > Edit > Edit Password > Update User.',
              'Si la acabas de cambiar, espera un minuto y vuelve a intentar.')
    except (InvalidURI, ConfigurationError, ValueError):
        aviso('La dirección de Atlas no está completa',
              'Cópiala otra vez en Atlas: Clusters > Connect > Drivers and Client Libraries.',
              'Debe empezar con mongodb+srv:// y va en un solo renglón.')
    except PyMongoError:
        aviso('No se pudo llegar a tu base de datos',
              'En Atlas: IP Access List > Add IP Address, escribe 0.0.0.0/0 y confirma.',
              'Debe decir Active.',
              'Espera un minuto y vuelve a intentar.')
    return False


def django(*args):
    r = subprocess.run([sys.executable, 'manage.py', *args], capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr).strip()


def revisar(codigo, salida):
    if codigo == 0:
        return True
    if codigo == 3:
        aviso('Agregaste un campo nuevo y ya tenías datos guardados',
              'Dale un valor inicial en models.py. Ejemplos:',
              "   color = models.CharField(max_length=50, default='')",
              '   cantidad = models.IntegerField(default=0)')
        return False
    ultima = salida.splitlines()[-1] if salida else ''
    propias = [l for l in salida.splitlines() if str(BASE / 'api') in l and 'management' not in l and l != ultima]
    aviso('Hay un error en tu código',
          *( [propias[-1].strip().replace(str(BASE) + '/', '')] if propias else []),
          ultima.replace(str(BASE) + '/', '')[:300],
          '', 'Copia estos renglones y pégalos en Claude con el prompt 5 de PROMPTS.md.')
    return False


def apagar_anterior():
    if PID.exists():
        try:
            os.killpg(int(PID.read_text()), signal.SIGTERM)
        except (ValueError, OSError):
            pass
        PID.unlink(missing_ok=True)


def main():
    preparar_archivos()
    conexion = probar_conexion()
    if not conexion:
        return 0 if conexion is None else 1  # Sin datos todavía no es un error
    print('Conexión con MongoDB: lista. Aplicando tus cambios...')
    if not revisar(*django('makemigrations', 'api', '--noinput')) or not revisar(*django('migrate', '--noinput')):
        return 1
    revisar(*django('crear_admin'))
    if not revisar(*django('revisar')):
        return 1
    apagar_anterior()
    nombre = os.environ.get('CODESPACE_NAME')
    dominio = os.environ.get('GITHUB_CODESPACES_PORT_FORWARDING_DOMAIN', 'app.github.dev')
    url = f'https://{nombre}-8000.{dominio}' if nombre else 'http://localhost:8000'
    p = subprocess.Popen([sys.executable, 'manage.py', 'runserver', '--insecure', '0.0.0.0:8000'], start_new_session=True)
    PID.write_text(str(p.pid))
    time.sleep(3)  # Para que este recuadro quede al final y a la vista
    if p.poll() is not None:
        aviso('La API no se pudo encender', 'Lee el último renglón de arriba, cópialo y pégalo en Claude.')
        return 1
    aviso('Tu API está encendida',
          f'Tu API:    {url}/api/', f'Tu panel:  {url}/admin/',
          'Tu usuario y contraseña están en el archivo mi_clave.env.',
          '', 'Para usar Postman: pestaña PUERTOS (Ports) > clic derecho en 8000 >',
          'Visibilidad del puerto (Port Visibility) > Público (Public). Se repite cada vez que abres tu entorno.')
    try:
        p.wait()
    except KeyboardInterrupt:
        apagar_anterior()
    return 0


if __name__ == '__main__':
    sys.exit(main())
