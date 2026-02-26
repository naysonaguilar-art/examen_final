from django.urls import path
from . import views

urlpatterns = [
    # ── Vista HTML Bootstrap (Pregunta b — lista visual) ─────────
    path('',        views.PlatoListView.as_view(),    name='platos_html_list'),
    path('nuevo/',  views.PlatoCreateView.as_view(),  name='platos_html_crear'),

    # ── a) ORM Consultas Avanzadas ────────────────────────────────
    path('orm/por-precio/',        views.platos_por_precio,      name='platos_por_precio'),
    path('orm/pedidos-hoy/',       views.pedidos_hoy,            name='pedidos_hoy'),
    path('orm/mas-vendidos/',      views.platos_mas_vendidos,    name='platos_mas_vendidos'),
    path('orm/actualizar-precio/', views.actualizar_precios,     name='actualizar_precios'),

    # ── b) VBC con DRF ────────────────────────────────────────────
    path('list/',   views.PlatoListAPIView.as_view(),    name='api_platos_list'),
    path('crear/',  views.PlatoCreateAPIView.as_view(),  name='api_platos_crear'),

    # ── d) Búsqueda con filtros ───────────────────────────────────
    path('buscar/', views.PlatoBusquedaAPIView.as_view(), name='api_platos_buscar'),

    # ── e) Eliminar plato — protegido con Token ───────────────────
    path('<int:pk>/eliminar/', views.PlatoDeleteAPIView.as_view(), name='api_plato_eliminar'),

    # ── f) Resumen Diario personalizado ──────────────────────────
    path('resumen-diario/', views.ResumenDiarioAPIView.as_view(), name='api_resumen_diario'),
]
