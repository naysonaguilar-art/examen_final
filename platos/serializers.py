from rest_framework import serializers
from .models import Platos

class PlatosSerializer(serializers.ModelSerializer):
    categoria_display = serializers.CharField(
        source='get_categoria_display', read_only=True
    )
    class Meta:
        model  = Platos
        fields = ['id', 'nombre', 'precio', 'categoria', 'categoria_display', 'disponible']
