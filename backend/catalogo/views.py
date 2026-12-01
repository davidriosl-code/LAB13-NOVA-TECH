from django.db.models import Case, When, Value, IntegerField
from rest_framework import generics
from .models import Categoria, Producto
from .serializers import CategoriaSerializer, ProductoSerializer

class CategoriaListView(generics.ListAPIView):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer

class ProductoListView(generics.ListAPIView):
    serializer_class = ProductoSerializer

    def get_queryset(self):
        consulta = Producto.objects.select_related('categoria').all()
        categoria = self.request.query_params.get('categoria')
        if categoria is not None:
            if categoria.isdecimal():
                return consulta.filter(categoria_id=int(categoria))
            return consulta.none()
        return consulta


class RecomendacionesView(generics.ListAPIView):
    serializer_class = ProductoSerializer
    pagination_class = None

    def get_queryset(self):
        consulta = Producto.objects.select_related('categoria').filter(cantidad_disponible__gt=0)
        categoria = self.request.query_params.get('categoria', '')
        if categoria.isdecimal() and len(categoria) <= 9:
            consulta = consulta.annotate(afinidad=Case(When(categoria_id=int(categoria), then=Value(1)), default=Value(0), output_field=IntegerField())).order_by('-afinidad', '-descuento', 'id')
        else:
            consulta = consulta.order_by('-descuento', 'id')
        return consulta[:3]
