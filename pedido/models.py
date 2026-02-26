from django.db import models
from comensales.models import Comensales
from meseros.models import Meseros
from platos.models import Platos

class Pedido(models.Model):
    ESTADOS = [
        ('pendiente', 'Pendiente'),
        ('entregado', 'Entregado'),
        ('pagado',    'Pagado'),
    ]
    fecha      = models.DateTimeField(auto_now_add=True)
    comensales = models.ForeignKey(Comensales, on_delete=models.CASCADE)
    mesero     = models.ForeignKey(Meseros, on_delete=models.SET_NULL, null=True, blank=True)
    estado     = models.CharField(max_length=20, choices=ESTADOS, default='pendiente')
    total      = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return f"Pedido #{self.id} – {self.comensales}"

    class Meta:
        verbose_name        = "Pedido"
        verbose_name_plural = "Pedidos"


class PedidoDetalle(models.Model):
    pedido   = models.ForeignKey(Pedido, on_delete=models.CASCADE, related_name='detalles')
    plato    = models.ForeignKey(Platos, on_delete=models.CASCADE)
    cantidad = models.PositiveIntegerField(default=1)
    subtotal = models.DecimalField(max_digits=8, decimal_places=2, default=0)

    def save(self, *args, **kwargs):
        self.subtotal = self.plato.precio * self.cantidad
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.plato} x{self.cantidad}"
