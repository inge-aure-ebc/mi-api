# Mi API

Este proyecto ya trae Python, Django y la seguridad configurados. Tú eliges el tema y haces los datos.

## Lo que sí vas a tocar

| Archivo | Qué haces ahí | Sesión |
| --- | --- | --- |
| `practicas` | Tus programas de Python | 3 a 17 |
| `conexion.env` | Pegar los datos de tu base de datos | 19 |
| `api/models.py` | Definir tus datos | 24 |
| `api/serializers.py` | Convertirlos a JSON | 24 |
| `api/views.py` | Crear, leer, actualizar, borrar y filtrar | 25 |
| `api/urls.py` y `api/admin.py` | Rutas y panel | 26 |

Los demás archivos ya están listos.

## Encender tu API

Presiona **Ctrl + Shift + B** (en Mac, **Cmd + Shift + B**). Guarda tus cambios en la base de datos y enciende la API. Hazlo cada vez que cambies algo en `api`.

Si algo falla, lee el recuadro que aparece abajo: te dice qué pasó y qué hacer.

## Ejecutar una práctica de Python

Abre el archivo de la carpeta `practicas` y presiona el botón ▶ de arriba a la derecha.

## Usar Postman

1. Abre la pestaña **PUERTOS**, haz clic derecho en el 8000 y elige **Visibilidad del puerto > Público**. Se repite cada vez que abres tu entorno.
2. En Postman, importa `postman/mi_api.postman_collection.json`.
3. En **Variables**, pega la dirección de tu API (sin `/api/` y sin diagonal al final) en `base_url`, y tu `ADMIN_CLAVE` de `conexion.env` en `clave`.
4. Cambia `GRUPOS`, `ELEMENTOS`, `CAMPO` y `grupo` por los nombres de tu tema.

## Al terminar la clase

1. Guarda tu avance: icono **Control de código fuente**, escribe qué hiciste, **Confirmar** y **Sincronizar cambios**.
2. Apaga tu entorno en github.com/codespaces: botón **...** > **Stop codespace**. Así no gastas tus horas gratuitas.

## Cuida tus datos

- No compartas `conexion.env`: tiene tus contraseñas.
- Usa datos inventados. Mientras el puerto sea público, cualquiera con la dirección puede ver tu API.
