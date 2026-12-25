"""Rutas principales. Ya están listas: las rutas de tu API van en api/urls.py."""
from django.contrib import admin
from django.shortcuts import redirect
from django.urls import include, re_path
from rest_framework_simplejwt import views as jwt_views

urlpatterns = [
    re_path(r'^$', lambda request: redirect('/api/')),
    re_path(r'^admin/', admin.site.urls),
    re_path(r'^api/token/$', jwt_views.TokenObtainPairView.as_view()),
    re_path(r'^api/token/refresh/$', jwt_views.TokenRefreshView.as_view()),
    re_path(r'^api/$', include('api.inicio')),
    re_path(r'^api/', include('api.urls')),
]

handler404 = 'api.errores.error_404'
handler500 = 'api.errores.error_500'
