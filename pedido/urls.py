from django.urls import path
from . import views

urlpatterns = [
    # Vista HTML
    path('',        views.PedidoListView.as_view(),    name='pedidos_html_list'),
    # c) Serializer — todos los pedidos con mesero y platos
    path('list/',   views.PedidoListAPIView.as_view(), name='api_pedidos_list'),
    # e) Crear pedido — PROTEGIDO con Token
    path('crear/',  views.PedidoCreateAPIView.as_view(), name='api_pedido_crear'),
]
