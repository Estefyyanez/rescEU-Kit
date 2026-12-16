# Documento 6. Memoria Técnica del Proyecto — rescEU-Kit

## 1. Tecnologías Utilizadas

- **Lenguaje y Framework:** Python 3.12 · Django 5.2.
- **Base de datos:** SQLite en desarrollo local (`db.sqlite3`); soporte PostgreSQL en producción mediante `dj-database-url` y `psycopg[binary]`.
- **Interfaz:** HTML5 semántico, CSS3 responsive accesible (WCAG 2.1 AA + modo alto contraste), JavaScript vanilla e ilustraciones SVG locales.
- **Documentos PDF:** ReportLab (`reportlab`).
- **Seguridad y Cifrado:** `cryptography.fernet.Fernet` para cifrado en reposo (RGPD), CSRF y autenticación oficial de Django.
- **Servidor y Estáticos en Render:** Gunicorn + WhiteNoise (`CompressedStaticFilesStorage`).
- **Testing y Calidad:** `pytest`, `pytest-django`, `flake8`.

---

## 2. Estructura de Carpetas

```text
rescEU-Kit/
├── config/                 # settings.py, urls.py, wsgi.py
├── app/
│   ├── exceptions/         # Jerarquía propia (RescEUError, StockInsuficienteError, etc.)
│   ├── models/             # Modelos ORM separados por dominio (catalogo, pedidos, alertas)
│   ├── services/           # Lógica de negocio (calculadora, carrito, pedido, alerta, pdf, seguridad, logging)
│   ├── views/              # Vistas delgadas por área (public, catalogo, carrito, admin_panel, cuenta)
│   ├── management/commands/# seed_kits (idempotente) y ensure_admin (por variables de entorno)
│   ├── templates/          # Plantillas HTML5 accesibles
│   └── static/             # CSS, JS e imágenes SVG locales
├── tests/                  # Suite pytest (21 pruebas automatizadas)
├── docs/                   # Documentación académica completa + dia_1/ + uml/
├── logs/                   # Logs rotativos en desarrollo local
├── build.sh                # Script de despliegue para Render
├── render.yaml             # Definición declarativa de servicio web en Render
└── requirements.txt
```

---

## 3. Arquitectura en Tres Capas

1. **Capa de Modelos (`app/models/`):** Define entidades relacionales, enumeraciones (`CategoriaKit`, `EstadoPedido`, `NivelEstadoAlerta`) y la restricción de integridad `kit_reservado_no_supera_total` (`stock_reservado <= stock_total`).
2. **Capa de Servicios (`app/services/`):** Encapsula toda la lógica de cálculo 72h, reglas de carrito, transacciones ACID de compra, gestión de Alerta Roja, cifrado Fernet, logging y generación PDF con ReportLab.
3. **Capa de Vistas y Rutas (`app/views/`, `app/urls.py`, `app/templates/`):** Maneja formularios HTTP, permisos de acceso, mensajes al usuario y captura limpia de excepciones de dominio.

---

## 4. Modelos de Datos

- **`Kit`:** `sku`, `nombre`, `categoria`, `descripcion`, `contenido_orientativo` (JSON), `imagen_static`, `precio`, `stock_total`, `stock_reservado`, `umbral_stock_bajo`, `bloqueado_alerta`. Propiedad calculada `stock_disponible = max(0, stock_total - stock_reservado)`.
- **`CalculoResiliencia`:** Guarda el historial de cálculos de usuarios autenticados (`adultos`, `ninos`, `mayores`, `total_personas`, `litros_agua_72h`, `calorias_kcal_72h`).
- **`Pedido` y `LineaPedido`:** Almacena cada pedido simulado (`codigo_pedido`, `total`, datos de ficha 72h, `checklist_json` y campos personales cifrados en reposo).
- **`EstadoAlerta` y `RegistroInventario`:** Estado global de Alerta Roja simulada y bitácora de auditoría administrativa.

---

## 5. Pruebas, Excepciones y Logging

- **Excepciones propias (`app/exceptions/errores.py`):** `RescEUError` como clase base, de la que heredan `CantidadInvalidaError`, `StockInsuficienteError`, `ProductoNoDisponibleError` y `AlertaRojaActivaError`.
- **Logging (`config/settings.py` + `app/services/logging_service.py`):**
  - En desarrollo local escribe en consola y en `logs/resceu_sistema.log` mediante `RotatingFileHandler`.
  - En Render (`RENDER=True`) registra en salida estándar (`StreamHandler`) porque el sistema de archivos del plan gratuito es efímero.
  - Nunca se registran contraseñas, tokens ni datos personales de contacto.
- **Tests (`tests/`):** 30 casos automatizados en `pytest` (26 funciones de prueba + casos parametrizados) cubriendo cálculos, rechazos de valores inválidos, catálogo, carrito, flujo completo web hasta PDF, rollback ACID, Alerta Roja por servicio y HTTP, stock reservado, permisos `is_staff`, generación PDF, cifrado RGPD y borrado de datos personales.

---

## 6. Seguridad, Privacidad RGPD y Gestión de Claves

- **Cifrado real en reposo (`RNF-04`):** Los campos `nombre_contacto_cifrado`, `telefono_cifrado` y `direccion_cifrada` se cifran con **Fernet (AES-128-CBC + HMAC-SHA256)** usando `RESCEU_ENCRYPTION_KEY` desde variable de entorno (fuera del código fuente). Nunca se usa Base64 como falso cifrado.
- **Minimización y borrado:** Solo se solicitan datos mínimos de demostración en el checkout simulado. En `Mi perfil`, cualquier usuario autenticado puede borrar sus cálculos guardados y vaciar sus datos personales cifrados mediante el botón *Borrar mis datos de prueba (RGPD)*.
- **Administración segura:** El comando `ensure_admin` crea el administrador exclusivamente leyendo `ADMIN_USERNAME` y `ADMIN_PASSWORD` desde variables de entorno, sin credenciales fijas en el repositorio.

---

## 7. Rendimiento y Accesibilidad (Notas de Verificación)

- **Rendimiento (`RNF-01`):** Se han evitado librerías CSS/JS externas pesadas y se emplean ilustraciones SVG locales ligeras para minimizar el peso de transferencia. *Limitación:* no se ha ejecutado una prueba de laboratorio con estrangulamiento real de red 3G/satélite sobre el entorno público, por lo que no se afirma cumplimiento verificado bajo esa condición de red hasta probar la URL desplegada.
- **Accesibilidad (`RNF-02`):** Se han implementado HTML5 semántico, `skip-link`, `:focus-visible`, etiquetas `<label>`, regiones `aria-live`, diseño responsive y conmutador de alto contraste. *Limitación:* corresponde a una verificación técnica inicial de implementación y no sustituye una auditoría WCAG 2.1 AA completa con herramientas externas y lectores de pantalla tras el despliegue.

---

## 8. Despliegue en GitHub y Render (Neon PostgreSQL)

- **Repositorio GitHub:** https://github.com/Estefyyanez/rescEU-Kit (`main`, commit verificado `ed8f9dd`, PR #1 `mejora-visual-pdf`).
- **Aplicación publicada en Render:** https://resceu-kit.onrender.com.
- **Tablero Kanban en GitHub Projects:** https://github.com/users/Estefyyanez/projects/3.
- **Aislamiento respecto a proyectos previos:** `rescEU-Kit` es un proyecto independiente en carpeta y base de datos propias, sin reutilizar recursos ni archivos de otros proyectos (`PadelUrban` o `PULSO`).
- **Base de datos persistente en producción (Neon):** Como el plan gratuito de Render limita a una base PostgreSQL activa por espacio de trabajo, `rescEU-Kit` utiliza **Neon PostgreSQL** en su plan gratuito conectado mediante `DATABASE_URL` con `ssl_require=True`, manteniendo SQLite exclusivamente para desarrollo local. En el plan gratuito de Render el servicio web entra en reposo tras inactividad y puede tardar unos segundos en responder en la primera petición.
