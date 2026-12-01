from django.test import TestCase
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.tokens import AccessToken
from django.urls import reverse
from .models import Categoria, Producto

class CatalogoAPITests(TestCase):
    def setUp(self):
        user = get_user_model().objects.create_user(username='catalogo_test')
        self.client.defaults['HTTP_AUTHORIZATION'] = 'Bearer ' + str(AccessToken.for_user(user))

    @classmethod
    def setUpTestData(cls):
        cls.cat = Categoria.objects.create(nombre='Audio', slug='audio')
        Categoria.objects.create(nombre='Gaming', slug='gaming')
        Producto.objects.create(
            nombre='Audífonos', descripcion='Prueba API', precio='199.90',
            imagen_url='/images/audifonos-pro.svg', cantidad_disponible=10, categoria=cls.cat
        )

    def test_obtener_categorias(self):
        response = self.client.get(reverse('categorias-list'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json()), 2)

    def test_obtener_productos_json(self):
        response = self.client.get(reverse('productos-list'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()[0]['categoria_nombre'], 'Audio')
        self.assertEqual(response.json()[0]['precio'], '199.90')

    def test_filtrar_por_categoria(self):
        response = self.client.get(reverse('productos-list'), {'categoria': self.cat.id})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json()), 1)
        response = self.client.get(reverse('productos-list'), {'categoria': 'no-valida'})
        self.assertEqual(response.json(), [])

    def test_precio_con_descuento(self):
        producto = Producto.objects.get(nombre='Audífonos')
        producto.descuento = 20
        producto.save()
        datos = self.client.get(reverse('productos-list')).json()[0]
        self.assertEqual(datos['precio_final'], '159.92')
        self.assertEqual(datos['descuento'], 20)

    def test_stock_actualizado(self):
        producto = Producto.objects.get(nombre='Audífonos')
        producto.cantidad_disponible = 3
        producto.save()
        self.assertEqual(self.client.get(reverse('productos-list')).json()[0]['cantidad_disponible'], 3)

    def test_recomendaciones_afinidad_y_stock(self):
        otra = Categoria.objects.get(slug='gaming')
        agotado = Producto.objects.create(nombre='Agotado', descripcion='Prueba', precio='100', imagen_url='/x.svg', cantidad_disponible=0, categoria=self.cat, descuento=90)
        oferta = Producto.objects.create(nombre='Oferta gaming', descripcion='Prueba', precio='100', imagen_url='/x.svg', cantidad_disponible=4, categoria=otra, descuento=50)
        datos = self.client.get(reverse('recomendaciones-list'), {'categoria': self.cat.id}).json()
        self.assertEqual(datos[0]['nombre'], 'Audífonos')
        self.assertIn(oferta.id, [p['id'] for p in datos])
        self.assertNotIn(agotado.id, [p['id'] for p in datos])

    def test_recomendaciones_maximo_tres(self):
        for i in range(5):
            Producto.objects.create(nombre=f'Producto {i}', descripcion='Prueba', precio='100', imagen_url='/x.svg', cantidad_disponible=2, categoria=self.cat)
        self.assertEqual(len(self.client.get(reverse('recomendaciones-list')).json()), 3)

    def test_descuento_no_supera_90(self):
        from django.core.exceptions import ValidationError
        producto = Producto.objects.get(nombre='Audífonos')
        producto.descuento = 91
        with self.assertRaises(ValidationError):
            producto.full_clean()
