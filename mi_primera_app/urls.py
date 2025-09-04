from django.urls import path, include
from rest_framework import routers
from . import views

router = routers.DefaultRouter()
router.register(r'autores', views.AutorViewSet)  # <-- endpoint para tu modelo Autor

urlpatterns = [
    path('', include(router.urls)),
]