from datetime import timedelta
from django.contrib.auth import get_user_model
from django.test import override_settings
from rest_framework.test import APITestCase
from rest_framework_simplejwt.tokens import AccessToken

class SeguridadJWTTests(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = get_user_model().objects.create_user(username='cliente_test', password='SoloPruebas#2026!')

    def tokens(self):
        r = self.client.post('/api/token/', {'username': 'cliente_test', 'password': 'SoloPruebas#2026!'}, format='json')
        self.assertEqual(r.status_code, 200)
        return r.json()

    def test_publico_sin_token(self):
        self.assertEqual(self.client.get('/api/publico').json(), {'mensaje': 'acceso publico'})

    def test_privado_sin_token(self):
        self.assertEqual(self.client.get('/api/privado').status_code, 401)

    def test_catalogo_sin_token(self):
        for ruta in ('productos/', 'categorias/', 'recomendaciones/'):
            self.assertEqual(self.client.get('/api/' + ruta).status_code, 401)

    def test_login_correcto_y_acceso(self):
        t = self.tokens()
        self.assertIn('refresh', t)
        self.client.credentials(HTTP_AUTHORIZATION='Bearer ' + t['access'])
        r = self.client.get('/api/privado')
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json()['usuario'], 'cliente_test')
        self.assertEqual(self.client.get('/api/productos/').status_code, 200)

    def test_password_incorrecta(self):
        r = self.client.post('/api/token/', {'username': 'cliente_test', 'password': 'incorrecta'}, format='json')
        self.assertEqual(r.status_code, 401)

    def test_token_invalido(self):
        self.client.credentials(HTTP_AUTHORIZATION='Bearer token-falso')
        self.assertEqual(self.client.get('/api/privado').status_code, 401)

    def test_token_expirado(self):
        token = AccessToken.for_user(self.user)
        token.set_exp(lifetime=timedelta(seconds=-60))
        self.client.credentials(HTTP_AUTHORIZATION='Bearer ' + str(token))
        self.assertEqual(self.client.get('/api/privado').status_code, 401)

    def test_refresh(self):
        t = self.tokens()
        r = self.client.post('/api/token/refresh/', {'refresh': t['refresh']}, format='json')
        self.assertEqual(r.status_code, 200)
        self.client.credentials(HTTP_AUTHORIZATION='Bearer ' + r.json()['access'])
        self.assertEqual(self.client.get('/api/privado').status_code, 200)

    def test_refresh_invalido(self):
        self.assertEqual(self.client.post('/api/token/refresh/', {'refresh': 'falso'}, format='json').status_code, 401)

    @override_settings(CORS_ALLOW_ALL_ORIGINS=False)
    def test_cors_origen_local(self):
        r = self.client.options('/api/privado', HTTP_ORIGIN='http://localhost:5173', HTTP_ACCESS_CONTROL_REQUEST_METHOD='GET', HTTP_ACCESS_CONTROL_REQUEST_HEADERS='authorization')
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.headers.get('Access-Control-Allow-Origin'), 'http://localhost:5173')

    @override_settings(CORS_ALLOW_ALL_ORIGINS=False)
    def test_cors_origen_no_permitido(self):
        r = self.client.options('/api/privado', HTTP_ORIGIN='https://ejemplo.invalid', HTTP_ACCESS_CONTROL_REQUEST_METHOD='GET')
        self.assertNotIn('Access-Control-Allow-Origin', r.headers)

    @override_settings(CORS_ALLOW_ALL_ORIGINS=True)
    def test_cors_modo_guia(self):
        r = self.client.options('/api/privado', HTTP_ORIGIN='https://ejemplo.invalid', HTTP_ACCESS_CONTROL_REQUEST_METHOD='GET')
        self.assertEqual(r.headers.get('Access-Control-Allow-Origin'), '*')
