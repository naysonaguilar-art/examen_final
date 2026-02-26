from rest_framework import serializers
from .models import Pedido, PedidoDetalle
from platos.serializers import PlatosSerializer
from meseros.serializers import MeserosSerializer

class PedidoDetalleSerializer(serializers.ModelSerializer):
    plato = PlatosSerializer(read_only=True)
    class Meta:
        model  = PedidoDetalle
        fields = ['plato', 'cantidad', 'subtotal']

class PedidoSerializer(serializers.ModelSerializer):
    """
    Serializer para Pedido (Orden).
    Muestra datos del mesero y de todos los platos del pedido.
    """
    mesero   = MeserosSerializer(read_only=True)
    detalles = PedidoDetalleSerializer(many=True, read_only=True)

    class Meta:
        model  = Pedido
        fields = ['id', 'fecha', 'estado', 'total', 'mesero', 'detalles']
