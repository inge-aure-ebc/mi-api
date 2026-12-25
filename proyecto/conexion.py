"""Lee conexion.env y arma la dirección de MongoDB."""
from pathlib import Path
from urllib.parse import quote_plus
import re

BASE = Path(__file__).resolve().parent.parent
ARCHIVO = BASE / 'conexion.env'


def leer():
    datos = {}
    if ARCHIVO.exists():
        for linea in ARCHIVO.read_text(encoding='utf-8').splitlines():
            linea = linea.strip()
            if linea and not linea.startswith('#') and '=' in linea:
                clave, valor = linea.split('=', 1)
                datos[clave.strip()] = valor.strip().strip('"\'')
    return datos


def direccion(datos):
    """Cambia <db_password> por la contraseña, ya codificada."""
    uri = datos.get('MONGODB_URI', '')
    clave = quote_plus(datos.get('MONGODB_PASSWORD', ''))
    return re.sub(r'<(db_)?password>', lambda m: clave, uri)
