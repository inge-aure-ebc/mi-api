"""Aplica tus cambios y enciende tu API. Se ejecuta con Ctrl + Shift + B (Mac: Cmd + Shift + B)."""
import os
import secrets
import shutil
import signal
import subprocess
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
ENV = BASE / 'conexion.env'
PID = Path('/tmp/mi_api.pid')
os.chdir(BASE)


def aviso(titulo, *pasos):
    print('\n' + '=' * 62 + f'\n  {titulo}\n' + '=' * 62)
    for p in pasos:
        print('  ' + p)
    print()


def preparar_archivo():
    if not ENV.exists():
        shutil.copy(BASE / 'conexion.env.ejemplo', ENV)
    lineas = ENV.read_text(encoding='utf-8').splitlines()
    for i, l in enumerate(lineas):
        if l.strip() == 'ADMIN_CLAVE=':
            lineas[i] = 'ADMIN_CLAVE=' + secrets.token_urlsafe(9)
        if l.strip() == 'CLAVE_SECRETA=':
            lineas[i] = 'CLAVE_SECRETA=' + secrets.token_urlsafe(48)
    ENV.write_text('\n'.join(lineas) + '\n', encoding='utf-8')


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
        return False
    if not datos['MONGODB_URI'].startswith(('mongodb+srv://', 'mongodb://')):
        aviso('La dirección de Atlas no está completa',
              'Cópiala otra vez en Atlas: Connect > Drivers.',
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
              'En Atlas: Database Access > Edit > Edit Password.')
    except (InvalidURI, ConfigurationError, ValueError):
        aviso('La dirección de Atlas no está completa',
              'Cópiala otra vez en Atlas: Connect > Drivers.',
              'Debe empezar con mongodb+srv:// y va en un solo renglón.')
    except PyMongoError:
        aviso('No se pudo llegar a tu base de datos',
              'En Atlas: Network Access > Add IP Address > Allow Access from Anywhere.',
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
    propias = [l for l in salida.splitlines() if str(BASE / 'api') in l]
    aviso('Hay un error en tu código',
          *( [propias[-1].strip().replace(str(BASE) + '/', '')] if propias else []),
          salida.splitlines()[-1][:300] if salida else '',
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
    preparar_archivo()
    if not probar_conexion():
        return 1
    print('Conexión con MongoDB: lista. Aplicando tus cambios...')
    if not revisar(*django('makemigrations', 'api', '--noinput')) or not revisar(*django('migrate', '--noinput')):
        return 1
    revisar(*django('crear_admin'))
    if not revisar(*django('check')):
        return 1
    apagar_anterior()
    nombre = os.environ.get('CODESPACE_NAME')
    dominio = os.environ.get('GITHUB_CODESPACES_PORT_FORWARDING_DOMAIN', 'app.github.dev')
    url = f'https://{nombre}-8000.{dominio}' if nombre else 'http://localhost:8000'
    from proyecto.conexion import leer
    d = leer()
    aviso('Tu API está encendida',
          f'Tu API:    {url}/api/', f'Tu panel:  {url}/admin/',
          f"Usuario:   {d.get('ADMIN_USUARIO')}   Contraseña: {d.get('ADMIN_CLAVE')}",
          '', 'Para usar Postman: pestaña PUERTOS > clic derecho en 8000 >',
          'Visibilidad del puerto > Público. Se repite cada vez que abres tu entorno.')
    p = subprocess.Popen([sys.executable, 'manage.py', 'runserver', '--insecure', '0.0.0.0:8000'], start_new_session=True)
    PID.write_text(str(p.pid))
    try:
        p.wait()
    except KeyboardInterrupt:
        apagar_anterior()
    return 0


if __name__ == '__main__':
    sys.exit(main())
