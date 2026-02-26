from django.db import models

class Platos(models.Model):
    CATEGORIAS = [
        ('entrada', 'Entrada'),
        ('fondo',   'Fondo'),
        ('postre',  'Postre'),
        ('bebida',  'Bebida'),
    ]
    nombre     = models.CharField(max_length=200, null=True, blank=True)
    precio     = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    categoria  = models.CharField(max_length=20, choices=CATEGORIAS, default='fondo')
    disponible = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.nombre}"

    class Meta:
        verbose_name        = "Plato"
        verbose_name_plural = "Platos"
