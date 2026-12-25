"""Configuración del proyecto. Ya está lista: solo cambiarás una línea en la sesión 28.

Tus datos de conexión van en conexion.env y tu API, en la carpeta api.
"""
from datetime import timedelta
from pathlib import Path

from proyecto.conexion import direccion, leer

BASE_DIR = Path(__file__).resolve().parent.parent
DATOS = leer()

SECRET_KEY = DATOS.get('CLAVE_SECRETA') or 'solo-para-practicas-de-clase-sin-datos-reales-0000'
DEBUG = DATOS.get('DEPURAR', 'si').lower() in ('si', 'sí')

# El entorno de clase cambia de dirección; por eso se aceptan todas.
ALLOWED_HOSTS = ['*']
CSRF_TRUSTED_ORIGINS = ['https://*.app.github.dev', 'http://localhost:8000', 'https://localhost:8000']
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')

INSTALLED_APPS = [
    'proyecto.apps.MongoAdminConfig',
    'proyecto.apps.MongoAuthConfig',
    'proyecto.apps.MongoContentTypesConfig',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'rest_framework',
    'rest_framework_simplejwt',
    'api',  # Tu API
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'proyecto.urls'
WSGI_APPLICATION = 'proyecto.wsgi.application'

TEMPLATES = [{
    'BACKEND': 'django.template.backends.django.DjangoTemplates',
    'DIRS': [],
    'APP_DIRS': True,
    'OPTIONS': {'context_processors': [
        'django.template.context_processors.request',
        'django.contrib.auth.context_processors.auth',
        'django.contrib.messages.context_processors.messages',
    ]},
}]

# Conexión con MongoDB (los datos vienen de conexion.env)
DATABASES = {
    'default': {
        'ENGINE': 'django_mongodb_backend',
        'HOST': direccion(DATOS) or 'mongodb://localhost:27017',
        'NAME': DATOS.get('NOMBRE_BASE') or 'mi_api',
        'OPTIONS': {'serverSelectionTimeoutMS': 10000},
    }
}
SILENCED_SYSTEM_CHECKS = ['urls.W001']
DEFAULT_AUTO_FIELD = 'django_mongodb_backend.fields.ObjectIdAutoField'
MIGRATION_MODULES = {
    'admin': 'mongo_migrations.admin',
    'auth': 'mongo_migrations.auth',
    'contenttypes': 'mongo_migrations.contenttypes',
}
SESSION_ENGINE = 'django.contrib.sessions.backends.signed_cookies'

# API y seguridad por token (sesiones 28 y 29)
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework_simplejwt.authentication.JWTAuthentication',
        'rest_framework.authentication.SessionAuthentication',
    ],
    'COERCE_DECIMAL_TO_STRING': False,  # Los precios salen como número
}
SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(minutes=30),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=1),
}

LANGUAGE_CODE = 'es-mx'
TIME_ZONE = 'America/Mexico_City'
USE_I18N = True
USE_TZ = True
STATIC_URL = 'static/'
