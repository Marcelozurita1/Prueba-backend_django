from rest_framework import viewsets
from .serializer import AutorSerializer  # <-- tu serializer real
from .models import Autor  # <-- tu modelo real

class AutorViewSet(viewsets.ModelViewSet):
    queryset = Autor.objects.all()
    serializer_class = AutorSerializer