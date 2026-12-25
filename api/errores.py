"""Páginas de error (sesión 27). El diseño se cambia en api/templates/errors."""
from django.shortcuts import render


def error_404(request, exception):
    return render(request, 'errors/error-404.html', status=404)


def error_500(request):
    return render(request, 'errors/error-500.html', status=500)
