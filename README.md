# rescEU-Kit — Prepárate para las próximas 72 horas

> **Aviso académico obligatorio:** `rescEU-Kit` es un proyecto académico de demostración para la evaluación práctica E2 de la UF2406 (Certificado IFCD0210). No constituye un servicio oficial de Protección Civil ni de la Unión Europea. Los pedidos y pagos son simulados.

---

## Presentación

**rescEU-Kit** es una plataforma web educativa desarrollada con **Python 3.12** y **Django 5.2** que ayuda a las familias a calcular los suministros orientativos necesarios para afrontar una emergencia durante 72 horas, explorar un catálogo de kits de demostración, simular pedidos con validación transaccional de inventario y descargar una **Ficha de Resiliencia Familiar en PDF**.

## Funcionalidades principales

- **Calculadora interactiva 72h (`RF-01`):** Calcula agua potable (`3 L/persona/día × 3 días`) y calorías (`2.000 kcal/persona/día × 3 días`) para adultos, niños y personas mayores, con recomendaciones de kits y guardado en ficha familiar.
- **Catálogo segmentado (`RF-02`):** Cuatro categorías (*Kit 72h Familiar*, *Kit Médico/Trauma*, *Kit Blackout Energético* y *Mochila de Evacuación Rápida "Go Bag"*), buscador, filtros, ficha técnica y comparador.
- **Carrito y checkout simulado (`RF-03`, `RNF-03`):** Validación estricta de stock disponible mediante transacciones ACID (`select_for_update`), impidiendo vender stock reservado o inexistente.
- **Panel protegido de Alerta Roja (`RF-04`):** Acceso restringido a usuarios `is_staff` para reservar stock para Protección Civil, activar/desactivar la Alerta Roja simulada y registrar auditoría.
- **Ficha de Resiliencia en PDF (`RF-05`):** Descarga automática de un PDF generado con **ReportLab**.
- **Extras didácticos:** Test orientativo de preparación, checklist interactiva imprimible vinculada al PDF, centro educativo de emergencias, modo de alto contraste WCAG y área de usuario.
- **Seguridad y privacidad (`RNF-04`):** Cifrado real en reposo con `cryptography.fernet.Fernet` usando `RESCEU_ENCRYPTION_KEY`, sin datos personales en logs y opción de borrado de datos de prueba.

## Tecnologías

- Python 3.12 · Django 5.2
- SQLite (local) · PostgreSQL mediante `dj-database-url` + `psycopg[binary]` (producción)
- HTML5 · CSS3 · JavaScript vanilla · SVG locales
- ReportLab · Cryptography (Fernet) · WhiteNoise · Gunicorn
- `pytest` · `pytest-django` · `flake8`

## Requisitos previos

- Python 3.12 instalado.
- Opcional para control de versiones: Git instalado (si no está instalado, la carpeta puede subirse manualmente a GitHub).

## Instalación y puesta en marcha en local (Windows PowerShell)

1. Crear y activar el entorno virtual:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
2. Instalar dependencias:
   ```powershell
   pip install -r requirements.txt
   ```
3. Configurar variables de entorno (opcional en desarrollo; puedes copiar `.env.example` a `.env`):
   - `DJANGO_DEBUG=True`
   - `RESCEU_ENCRYPTION_KEY=` (en desarrollo se deriva de `SECRET_KEY`; en producción debe definirse una clave Fernet propia).
4. Ejecutar migraciones:
   ```powershell
   python manage.py migrate
   ```
5. Cargar los cuatro kits iniciales de demostración (comando idempotente):
   ```powershell
   python manage.py seed_kits
   ```
6. Crear usuario administrador de forma segura mediante variables de entorno (sin escribir contraseñas en el código):
   ```powershell
   $env:ADMIN_USERNAME="admin_demo"
   $env:ADMIN_EMAIL="admin@ejemplo.local"
   $env:ADMIN_PASSWORD="TuPasswordSegura123!"
   python manage.py ensure_admin
   ```
7. Arrancar el servidor local:
   ```powershell
   python manage.py runserver
   ```
   Abrir en el navegador: `http://127.0.0.1:8000/`.

## Pruebas automáticas

Ejecutar la suite completa con `pytest`:

```powershell
pytest
```

## Despliegue en Render

El repositorio incluye `requirements.txt`, `build.sh`, `.python-version` y `render.yaml`:

- **Build Command:** `./build.sh`
- **Start Command:** `gunicorn config.wsgi:application`
- **Variables de entorno recomendadas en Render:**
  - `DJANGO_DEBUG=False`
  - `DJANGO_SECRET_KEY` (generada automáticamente por Render)
  - `RESCEU_ENCRYPTION_KEY` (clave secreta para cifrado Fernet en reposo)
  - `DATABASE_URL` (cadena PostgreSQL de una base persistente externa gratuita, como Neon o Supabase, si la única PostgreSQL gratuita de Render ya está asignada a otro proyecto)
  - `ADMIN_USERNAME`, `ADMIN_EMAIL`, `ADMIN_PASSWORD` (para crear el administrador de demostración de forma segura en el despliegue)

## Documentación del proyecto

- [Análisis y Requisitos (ERS, INVEST, Gherkin, RTM)](./docs/01_analisis_y_requisitos.md)
- [Modelado UML (Casos de uso, Clases, Secuencia)](./docs/02_modelado_uml.md)
- [Planificación Scrum](./docs/03_planificacion_scrum.md)
- [Tablero Kanban](./docs/04_tablero_kanban.md)
- [Manual de Usuario](./docs/05_manual_usuario.md)
- [Memoria Técnica](./docs/06_memoria_tecnica.md)
- [Guion de Presentación y Rúbrica](./docs/07_guion_presentacion_y_rubrica.md)
- [Evidencias del Día 1](./docs/dia_1/04_evidencias_dia_1.md)

## Limitaciones conocidas

- Los pagos, pedidos y alertas de Protección Civil son simulaciones académicas.
- No se incluyen capturas de pantalla hasta ejecutar y verificar visualmente la aplicación en navegador.
- El cumplimiento completo de rendimiento 3G/satélite (`RNF-01`) y WCAG 2.1 AA (`RNF-02`) requiere medición posterior en la URL pública desplegada.

## Créditos

Proyecto académico desarrollado para la evaluación práctica **E2 — UF2406** (Certificado de Profesionalidad **IFCD0210**).
