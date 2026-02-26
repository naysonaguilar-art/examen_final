from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.utils import timezone
from django.db.models import Sum, F
from django.views import View

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication

from .models import Platos
from .serializers import PlatosSerializer


# ══════════════════════════════════════════════════════════
# a) ORM y Consultas Avanzadas
# ══════════════════════════════════════════════════════════

def platos_por_precio(request):
    """1. Todos los platos disponibles ordenados por precio (ASC)."""
    platos = Platos.objects.filter(disponible=True).order_by('precio')
    data   = list(platos.values('id', 'nombre', 'precio', 'categoria'))
    return JsonResponse({'platos_por_precio': data})


def pedidos_hoy(request):
    """2. Pedidos del día de hoy."""
    from pedido.models import Pedido
    hoy    = timezone.now().date()
    qs     = Pedido.objects.filter(fecha__date=hoy)
    data   = list(qs.values('id', 'fecha', 'estado', 'total'))
    return JsonResponse({'pedidos_hoy': data, 'total': qs.count()})


def platos_mas_vendidos(request):
    """3. Los 4 platos más vendidos."""
    from pedido.models import PedidoDetalle
    top4 = (PedidoDetalle.objects
            .values('plato__nombre')
            .annotate(total_vendido=Sum('cantidad'))
            .order_by('-total_vendido')[:4])
    return JsonResponse({'top_4_mas_vendidos': list(top4)})


def actualizar_precios(request):
    """4. Actualiza +2 soles a todos los platos."""
    if request.method == 'POST':
        n = Platos.objects.update(precio=F('precio') + 2)
        return JsonResponse({'mensaje': f'{n} platos actualizados (+S/ 2.00)'})
    return JsonResponse({'error': 'Solo método POST'}, status=405)


# ══════════════════════════════════════════════════════════
# b) Vistas Basadas en Clase con DRF
# ══════════════════════════════════════════════════════════

class PlatoListAPIView(APIView):
    """Lista todos los platos — GET."""
    def get(self, request):
        platos     = Platos.objects.all().order_by('precio')
        serializer = PlatosSerializer(platos, many=True)
        return Response(serializer.data)


class PlatoCreateAPIView(APIView):
    """Crea un nuevo plato — POST."""
    def post(self, request):
        serializer = PlatosSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ══════════════════════════════════════════════════════════
# e) Eliminar plato — PROTEGIDO con Token
# ══════════════════════════════════════════════════════════

class PlatoDeleteAPIView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes     = [IsAuthenticated]

    def delete(self, request, pk):
        plato = get_object_or_404(Platos, pk=pk)
        plato.delete()
        return Response({'mensaje': f'Plato #{pk} eliminado'}, status=status.HTTP_204_NO_CONTENT)


# ══════════════════════════════════════════════════════════
# d) Búsqueda con filtros (nombre, categoría, rango precio)
# ══════════════════════════════════════════════════════════

class PlatoBusquedaAPIView(APIView):
    """
    GET /api/platos/buscar/?nombre=lomo&categoria=fondo&precio_min=10&precio_max=30
    """
    def get(self, request):
        qs         = Platos.objects.all()
        nombre     = request.query_params.get('nombre')
        categoria  = request.query_params.get('categoria')
        precio_min = request.query_params.get('precio_min')
        precio_max = request.query_params.get('precio_max')

        if nombre:
            qs = qs.filter(nombre__icontains=nombre)
        if categoria:
            qs = qs.filter(categoria__iexact=categoria)
        if precio_min:
            qs = qs.filter(precio__gte=precio_min)
        if precio_max:
            qs = qs.filter(precio__lte=precio_max)

        serializer = PlatosSerializer(qs, many=True)
        return Response({'resultados': serializer.data, 'cantidad': qs.count()})


# ══════════════════════════════════════════════════════════
# f) Resumen Diario — Endpoint personalizado
# ══════════════════════════════════════════════════════════

class ResumenDiarioAPIView(APIView):
    """
    GET /api/resumen-diario/
    Total pedidos, monto vendido y plato más vendido del día.
    """
    def get(self, request):
        from pedido.models import Pedido, PedidoDetalle
        hoy  = timezone.now().date()
        qs   = Pedido.objects.filter(fecha__date=hoy)

        total_pedidos = qs.count()
        monto_total   = qs.aggregate(total=Sum('total'))['total'] or 0

        plato_top = (PedidoDetalle.objects
                     .filter(pedido__fecha__date=hoy)
                     .values('plato__nombre')
                     .annotate(vendidos=Sum('cantidad'))
                     .order_by('-vendidos')
                     .first())

        return Response({
            'fecha'              : str(hoy),
            'total_pedidos'      : total_pedidos,
            'monto_total_vendido': float(monto_total),
            'plato_mas_vendido'  : plato_top['plato__nombre'] if plato_top else 'Sin datos',
        })


# ══════════════════════════════════════════════════════════
# Vistas HTML con Bootstrap (para evidencia visual)
# ══════════════════════════════════════════════════════════

class PlatoListView(View):
    """Vista HTML — lista platos con filtros Bootstrap."""
    def get(self, request):
        qs        = Platos.objects.all().order_by('precio')
        nombre    = request.GET.get('nombre', '')
        categoria = request.GET.get('categoria', '')
        pmin      = request.GET.get('precio_min', '')
        pmax      = request.GET.get('precio_max', '')

        if nombre:    qs = qs.filter(nombre__icontains=nombre)
        if categoria: qs = qs.filter(categoria__iexact=categoria)
        if pmin:      qs = qs.filter(precio__gte=pmin)
        if pmax:      qs = qs.filter(precio__lte=pmax)

        return render(request, 'platos/platos_list.html', {
            'platos'    : qs,
            'categorias': Platos.CATEGORIAS,
        })


class PlatoCreateView(View):
    """Vista HTML — crear plato."""
    def get(self, request):
        return render(request, 'platos/plato_form.html',
                      {'categorias': Platos.CATEGORIAS})

    def post(self, request):
        nombre    = request.POST.get('nombre', '').strip()
        precio    = request.POST.get('precio', '')
        categoria = request.POST.get('categoria', 'fondo')
        disponible = request.POST.get('disponible') == 'on'
        if nombre and precio:
            Platos.objects.create(nombre=nombre, precio=precio,
                                  categoria=categoria, disponible=disponible)
            return redirect('platos_html_list')
        return render(request, 'platos/plato_form.html',
                      {'error': 'Nombre y precio son obligatorios',
                       'categorias': Platos.CATEGORIAS})
