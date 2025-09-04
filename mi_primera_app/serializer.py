from rest_framework import serializers
from .models import Autor  # <-- tu modelo real

class AutorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Autor
        fields = '__all__'  # trae todos los campos del modelo