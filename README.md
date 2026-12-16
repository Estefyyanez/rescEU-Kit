# rescEU-Kit — Prepárate para las próximas 72 horas

> **Aviso informativo:** `rescEU-Kit` es un prototipo formativo desarrollado para la evaluación práctica E2 de la unidad formativa **UF2406** (Certificado **IFCD0210**). No constituye un servicio oficial de Protección Civil ni de la Unión Europea; los pedidos, precios y pagos son simulados sin transacción económica real.

---

## Enlaces públicos del proyecto

- **Aplicación en producción (Render + Neon PostgreSQL):** https://resceu-kit.onrender.com
- **Repositorio definitivo en GitHub (`main`):** https://github.com/Estefyyanez/rescEU-Kit
- **Tablero Kanban en GitHub Projects:** https://github.com/users/Estefyyanez/projects/3

---

## Presentación

**rescEU-Kit** es una plataforma web desarrollada con **Python 3.12** y **Django 5.2** que ayuda a las familias a calcular los suministros orientativos necesarios para afrontar una emergencia durante 72 horas, explorar un catálogo segmentado de kits de preparación, simular solicitudes con validación transaccional de inventario y descargar una **Ficha de preparación familiar en PDF**.

## Funcionalidades principales

- **Calculadora de necesidades 72h (`RF-01`):** Calcula agua potable (`3 L/persona/día × 3 días`) y calorías orientativas (`2.000 kcal/persona/día × 3 días`) para adultos, niños y personas mayores, con recomendaciones de kits y guardado en ficha familiar.
- **Catálogo segmentado (`RF-02`):** Cuatro categorías (*Kit 72h Familiar*, *Kit Médico/Trauma*, *Kit Blackout Energético* y *Mochila de Evacuación Rápida "Go Bag"*), buscador, filtros, ficha técnica y comparador.
- **Mi carrito y solicitud simulada (`RF-03`, `RNF-03`):** Validación estricta de stock disponible mediante transacciones ACID (`select_for_update`), impidiendo vender stock reservado o inexistente.
- **Centro de gestión de inventario y alertas (`RF-04`):** Panel protegido (`/panel-alerta/`) exclusivo para usuarios `is_staff` para reservar existencias prioritarias, activar/desactivar el simulacro de Alerta Roja y registrar auditoría.
- **Ficha de preparación familiar en PDF (`RF-05`):** Descarga automática de un PDF generado con **ReportLab** tras confirmar la solicitud.
- **Herramientas adicionales:** Test orientativo de preparación, checklist interactiva imprimible vinculada al PDF, centro educativo de emergencias, modo de alto contraste y área de usuario.
- **Seguridad y privacidad (`RNF-04`):** Cifrado real en reposo con `cryptography.fernet.Fernet` usando `RESCEU_ENCRYPTION_KEY`, sin datos personales en logs y borrado de datos personales de prueba en el perfil.

## Tecnologías

- Python 3.12 · Django 5.2
- SQLite (desarrollo local) · PostgreSQL en **Neon** mediante `dj-database-url` + `psycopg[binary]` (producción en Render)
- HTML5 · CSS3 · JavaScript vanilla · SVG locales
- ReportLab · Cryptography (Fernet) · WhiteNoise · Gunicorn
- `pytest` · `pytest-django` · `flake8`

## Requisitos previos

- Python 3.12 instalado.
- Opcional para control de versiones en local: Git (el repositorio también puede actualizarse mediante subida manual o Pull Request en GitHub).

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
   - `RESCEU_ENCRYPTION_KEY=` (en desarrollo se deriva de `SECRET_KEY`; en producción debe definirse una clave propia).
4. Ejecutar migraciones:
   ```powershell
   python manage.py migrate
   ```
5. Cargar los cuatro kits iniciales de forma idempotente:
   ```powershell
   python manage.py seed_kits
   ```
6. Crear usuario administrador de forma segura mediante variables de entorno (sin escribir contraseñas en el código):
   ```powershell
   $env:ADMIN_USERNAME="admin_resceu"
   $env:ADMIN_EMAIL="admin@ejemplo.local"
   $env:ADMIN_PASSWORD="TuPasswordSegura123!"
   python manage.py ensure_admin
   ```
7. Arrancar el servidor local:
   ```powershell
   python manage.py runserver
   ```
   Abrir en el navegador: `http://127.0.0.1:8000/`.

## Pruebas automáticas y calidad

Comprobaciones ejecutadas y verificadas sobre el repositorio local sincronizado con `main`:

- Verificación del proyecto Django:
  ```powershell
  python manage.py check
  ```
- Suite de pruebas automatizadas (`30 passed`):
  ```powershell
  pytest
  ```
- Revisión de estilo PEP 8 (`0 errores`):
  ```powershell
  flake8 app config tests --max-line-length=100 --exclude=app/migrations
  ```

## Despliegue en Render + Neon PostgreSQL

El proyecto incluye `requirements.txt`, `build.sh`, `.python-version` y `render.yaml`:

- **Build Command:** `bash build.sh`
- **Start Command:** `gunicorn config.wsgi:application`
- **Variables de entorno en Render:**
  - `DJANGO_DEBUG=False`
  - `DJANGO_SECRET_KEY`
  - `RESCEU_ENCRYPTION_KEY`
  - `DATABASE_URL` (cadena PostgreSQL de **Neon** con SSL requerido)
  - `ADMIN_USERNAME`, `ADMIN_EMAIL`, `ADMIN_PASSWORD`

## Diagramas UML y Documentación del proyecto

- **Diagramas UML:** [Resumen y diagramas Mermaid](./docs/02_modelado_uml.md) · Fuentes PlantUML: [Casos de uso](./docs/uml/01_casos_de_uso.puml) · [Clases de dominio](./docs/uml/02_clases_dominio.puml) · [Secuencia de checkout](./docs/uml/03_secuencia_checkout.puml)
- **Análisis y Requisitos (ERS, INVEST, Gherkin, RTM):** [docs/01_analisis_y_requisitos.md](./docs/01_analisis_y_requisitos.md)
- **Planificación Scrum y reconciliación con GitHub Projects:** [docs/03_planificacion_scrum.md](./docs/03_planificacion_scrum.md)
- **Tablero Kanban (GitHub Projects):** [docs/04_tablero_kanban.md](./docs/04_tablero_kanban.md)
- **Manual de Usuario:** [docs/05_manual_usuario.md](./docs/05_manual_usuario.md)
- **Memoria Técnica:** [docs/06_memoria_tecnica.md](./docs/06_memoria_tecnica.md)
- **Guion de Presentación y Tabla de Cumplimiento E2:** [docs/07_guion_presentacion_y_rubrica.md](./docs/07_guion_presentacion_y_rubrica.md)
- **Evidencias históricas del Día 1:** [docs/dia_1/04_evidencias_dia_1.md](./docs/dia_1/04_evidencias_dia_1.md)

## Limitaciones verificadas

- Los pedidos, precios, pagos y alertas de inventario son simulaciones educativas sin cobro ni envío real.
- **`RNF-01` (Rendimiento < 1,2 s bajo red 3G/satélite):** aunque la aplicación evita dependencias CDN pesadas y usa SVG locales ligeros, **no se ha ejecutado una medición específica bajo estrangulamiento de red 3G/satélite** sobre el entorno desplegado (y el plan gratuito de Render presenta latencia de arranque en frío tras periodos de inactividad).
- **`RNF-02` (Accesibilidad WCAG 2.1 AA):** se han implementado medidas técnicas esenciales (HTML5 semántico, `skip-link`, `:focus-visible`, etiquetas, `aria-live`, diseño responsive y modo alto contraste), pero **no se ha realizado una auditoría completa con herramientas especializadas ni lectores de pantalla**, por lo que no se afirma cumplimiento certificado integral.
- En el tablero de GitHub Projects figuran 4 tarjetas (`#4`, `#11`, `#12`, `#13`) pendientes de mover manualmente a `Done` aunque su código, documentación y pruebas ya constan en el repositorio.

## Créditos

Proyecto académico desarrollado para la evaluación práctica **E2 — UF2406** (Certificado de Profesionalidad **IFCD0210**).
