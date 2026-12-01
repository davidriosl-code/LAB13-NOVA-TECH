# NOVA TECH — Laboratorio 15
Continuación del laboratorio 14. La configuración Django existente se llama config (equivale a backend en la guía). Se añade la aplicación api.

## Windows PowerShell: instalación desde cero
```powershell
cd D:\
git clone --branch lab15-nova-tech https://github.com/davidriosl-code/LAB13-NOVA-TECH.git lab15
cd D:\lab15\backend
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py seed_lab13
.\.venv\Scripts\python.exe manage.py seed_lab14
.\.venv\Scripts\python.exe manage.py createsuperuser
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py test catalogo api
.\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000
```
En otra terminal:
```powershell
cd D:\lab15\frontend
npm.cmd install
npm.cmd run build
npm.cmd run dev
```
Abre la URL de Vite. Usa las credenciales del usuario que creaste. La contraseña no está en el repositorio.

## Postman
Importa LAB15_Postman.postman_collection.json. En Variables configura username y password de tu usuario local (valores locales, no compartidos). Ejecuta las solicitudes en orden. Los scripts guardan los tokens para la siguiente petición. Al finalizar, borra las variables locales de contraseña y tokens. No captures tokens ni contraseñas legibles en el informe.

| Solicitud | Resultado esperado |
|---|---|
| GET /api/publico | 200 sin token |
| GET /api/privado | 401 sin token |
| POST /api/token/ | 200, access y refresh |
| GET /api/privado (Bearer access) | 200 |
| GET /api/productos/ (Bearer access) | 200 |
| GET /api/privado (Bearer falso) | 401 |
| POST /api/token/refresh/ | 200, nuevo access |

## CORS
Django 5 usa MIDDLEWARE, no MIDDLEWARE_CLASSES. CorsMiddleware está antes de CommonMiddleware. Por defecto se permiten los orígenes locales de Vite. Para reproducir explícitamente el paso 9 de la guía (todos los orígenes), antes de iniciar Django ejecutar:
```powershell
$env:LAB15_CORS_ALL = "1"
```
Solo en el entorno local de laboratorio. En producción no habilitar todos los orígenes. CORS no sustituye la autenticación.

## Evidencias
1. Instalación de dependencias, migraciones y creación del usuario (sin mostrar contraseña).
2. settings.py: aplicaciones, JWT y CORS.
3. api/views.py: AllowAny e IsAuthenticated.
4. api/urls.py y config/urls.py: rutas y tokens.
5. Postman: acceso público 200, privado sin token 401, login 200 con tokens ocultos, privado con Bearer 200, token falso 401, refresh 200.
6. React: LoginPage.tsx, auth.ts, App.tsx y catalogo.ts.
7. Pantalla de login, credenciales incorrectas, sesión iniciada y catálogo protegido.
8. Cerrar sesión, comprobar que sessionStorage no contiene nova_tech_access, recargar y comprobar que el catálogo no aparece.
9. Pruebas automáticas y compilación React.
10. Rama lab15-nova-tech en GitHub.

## Alcance de seguridad
El navegador guarda únicamente el access token en sessionStorage por un máximo de 15 minutos; al cerrar sesión lo elimina. Un token copiado previamente puede seguir siendo válido hasta expirar; esto no equivale a revocación del JWT en el servidor. La API de refresh se demuestra en Postman. sessionStorage es accesible para JavaScript y no elimina el riesgo XSS; este proyecto local no pretende ser una arquitectura de producción. Para producción: HTTPS, configuración DEBUG=False, gestión de secretos y estrategia de revocación/almacenamiento segura. La clave local se genera automáticamente y está excluida de Git.
