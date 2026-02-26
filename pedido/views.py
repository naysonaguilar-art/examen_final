from django.shortcuts import render, redirect, get_object_or_404
from django.views import View

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication
from rest_framework import status

from .models import Pedido, PedidoDetalle
from .serializers import PedidoSerializer
from platos.models import Platos
from meseros.models import Meseros
from comensales.models import Comensales


class PedidoListAPIView(APIView):
    """c) Serializer — todos los pedidos con mesero y platos."""
    def get(self, request):
        pedidos    = Pedido.objects.all().order_by('-fecha')
        serializer = PedidoSerializer(pedidos, many=True)
        return Response({'pedidos': serializer.data})


class PedidoCreateAPIView(APIView):
    """e) Crear pedido — PROTEGIDO con Token."""
    authentication_classes = [TokenAuthentication]
    permission_classes     = [IsAuthenticated]

    def post(self, request):
        """
        Body esperado:
        {
          "comensales": 1,
          "mesero": 2,
          "platos": [{"plato_id": 1, "cantidad": 2}, ...]
        }
        """
        comensal_id = request.data.get('comensales')
        mesero_id   = request.data.get('mesero')
        platos_data = request.data.get('platos', [])

        if not comensal_id or not platos_data:
            return Response({'error': 'comensales y platos son obligatorios'},
                            status=status.HTTP_400_BAD_REQUEST)

        pedido = Pedido.objects.create(
            comensales_id=comensal_id,
            mesero_id=mesero_id,
        )
        total = 0
        for item in platos_data:
            plato = get_object_or_404(Platos, pk=item['plato_id'])
            det   = PedidoDetalle.objects.create(
                pedido=pedido, plato=plato, cantidad=item.get('cantidad', 1)
            )
            total += det.subtotal
        pedido.total = total
        pedido.save()

        serializer = PedidoSerializer(pedido)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


# Vista HTML
class PedidoListView(View):
    def get(self, request):
        pedidos = Pedido.objects.select_related('comensales', 'mesero').order_by('-fecha')
        return render(request, 'pedido/pedidos_list.html', {'pedidos': pedidos})
