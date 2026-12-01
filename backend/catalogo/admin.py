from django.contrib import admin
from .models import Categoria, Producto

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'slug')
    prepopulated_fields = {'slug': ('nombre',)}
    search_fields = ('nombre',)

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'categoria', 'precio', 'descuento', 'precio_final', 'cantidad_disponible', 'estado_stock')
    list_filter = ('categoria',)
    search_fields = ('nombre', 'descripcion')
    list_editable = ('precio', 'descuento', 'cantidad_disponible')

    @admin.display(description='Estado de inventario')
    def estado_stock(self, obj):
        if obj.cantidad_disponible == 0:
            return 'Agotado'
        if obj.cantidad_disponible <= 5:
            return 'Stock bajo'
        return 'Disponible'
