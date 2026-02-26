from django.contrib import admin
from .models import Platos

@admin.register(Platos)
class PlatosAdmin(admin.ModelAdmin):
    list_display  = ['id', 'nombre', 'precio', 'categoria', 'disponible']
    list_filter   = ['categoria', 'disponible']
    search_fields = ['nombre']
