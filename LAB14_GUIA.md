# NOVA TECH — Laboratorio 14

Continuación del Lab 13 de Desarrollo de Aplicaciones Empresariales.

## Objetivos y alcance
- Facilitar la búsqueda de accesorios tecnológicos a estudiantes, gamers, trabajadores y público general.
- Ofrecer catálogo responsivo, filtrado, búsqueda y precios en soles.
- Gestionar stock y promociones en Django Admin.
- Recomendar hasta tres productos disponibles según categoría elegida y descuento. No usa IA ni historial personal.

## Instalación (PowerShell)
Clona la rama del laboratorio 14 en una carpeta nueva:
```powershell
git clone --branch lab14-nova-tech https://github.com/davidriosl-code/LAB13-NOVA-TECH.git LAB14-NOVA-TECH
cd LAB14-NOVA-TECH\backend
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py seed_lab13
.\.venv\Scripts\python.exe manage.py seed_lab14
.\.venv\Scripts\python.exe manage.py createsuperuser
.\.venv\Scripts\python.exe manage.py test catalogo
.\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000
```
En otra terminal, dentro de LAB14-NOVA-TECH:
```powershell
cd frontend
npm.cmd ci
npm.cmd run build
npm.cmd run dev
```
Abre la URL de Vite. En una base con datos existentes, omite seed_lab13 para no restablecer precios y stock.

## Evidencias a obtener (no son resultados ejecutados)
1. Inicio, catálogo y ofertas en escritorio.
2. Vista móvil de 390 px mediante DevTools.
3. Django Admin (http://127.0.0.1:8000/admin/): editar cantidad y descuento; guardar.
4. Actualizar catálogo; comprobar precio final, stock bajo (1–5) y agotado (0).
5. Buscar Mouse y filtrar Gaming.
6. Mostrar precio original, descuento y precio final; comprobar el filtro Solo ofertas.
7. Seleccionar Audio/Gaming y comprobar recomendaciones disponibles en cada caso.
8. Mostrar JSON de http://127.0.0.1:8000/api/recomendaciones/ y del endpoint con ?categoria=ID.
9. Capturar modelos, serializer, vistas, admin, ProductCard y CatalogoPage.
10. Capturar resultados de pruebas y compilación y enlace GitHub.

## Notas
- El descuento es un entero de 0 a 90; el precio final se calcula con Decimal en el servidor.
- El panel de inventario requiere un usuario administrador de Django. No publicar contraseñas.
- Se actualizan los datos al pulsar Actualizar catálogo e inventario. No hay sincronización push.
- No se añadieron compras, pagos ni carrito: no se requieren en la guía del laboratorio 14.
