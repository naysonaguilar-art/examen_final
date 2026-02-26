from django.contrib import admin
from .models import Pedido, PedidoDetalle

class DetalleInline(admin.TabularInline):
    model = PedidoDetalle
    extra = 0

@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display  = ['id', 'comensales', 'mesero', 'estado', 'total', 'fecha']
    list_filter   = ['estado']
    inlines       = [DetalleInline]
