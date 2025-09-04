from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView  # Para redirigir la raíz

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('mi_primera_app.urls')),  # Tu app con la API
    path('', RedirectView.as_view(url='/api/', permanent=True)),  # Redirige '/' a '/api/'
]