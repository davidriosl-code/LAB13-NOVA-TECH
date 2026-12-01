from django.urls import path
from .views import CategoriaListView, ProductoListView, RecomendacionesView

urlpatterns = [
    path('categorias/', CategoriaListView.as_view(), name='categorias-list'),
    path('recomendaciones/', RecomendacionesView.as_view(), name='recomendaciones-list'),
    path('productos/', ProductoListView.as_view(), name='productos-list'),
]
