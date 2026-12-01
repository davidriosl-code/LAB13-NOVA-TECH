from decimal import Decimal, ROUND_HALF_UP
from django.core.validators import MaxValueValidator
from django.db import models

class Categoria(models.Model):
    nombre = models.CharField(max_length=80, unique=True)
    slug = models.SlugField(max_length=100, unique=True)

    class Meta:
        ordering = ['nombre']
        verbose_name = 'Categoría'
        verbose_name_plural = 'Categorías'

    def __str__(self):
        return self.nombre

class Producto(models.Model):
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField()
    precio = models.DecimalField(max_digits=9, decimal_places=2)
    descuento = models.PositiveSmallIntegerField(default=0, validators=[MaxValueValidator(90)], help_text='Porcentaje de descuento (0 a 90)')
    imagen_url = models.CharField(max_length=255, help_text='Ruta local (/images/...) o URL externa')
    cantidad_disponible = models.PositiveIntegerField(default=0)
    categoria = models.ForeignKey(Categoria, on_delete=models.PROTECT, related_name='productos')

    class Meta:
        ordering = ['id']
        constraints = [models.CheckConstraint(condition=models.Q(descuento__lte=90), name='producto_descuento_max_90')]
        verbose_name = 'Producto'
        verbose_name_plural = 'Productos'

    def __str__(self):
        return self.nombre

    @property
    def precio_final(self):
        return (self.precio * (Decimal(100) - Decimal(self.descuento)) / Decimal(100)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
