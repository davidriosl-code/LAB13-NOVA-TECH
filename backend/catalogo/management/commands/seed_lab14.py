from django.core.management.base import BaseCommand
from catalogo.models import Producto

class Command(BaseCommand):
    help = 'Activa promociones de demostración en tres productos existentes sin alterar el stock.'

    def handle(self, *args, **kwargs):
        ofertas = {'Audífonos Studio Pro': 20, 'Mouse Gamer Vector': 15, 'Webcam Vision HD': 10}
        for nombre, descuento in ofertas.items():
            n = Producto.objects.filter(nombre=nombre).update(descuento=descuento)
            self.stdout.write(f'{nombre}: {descuento}% ({n} actualizado)')
