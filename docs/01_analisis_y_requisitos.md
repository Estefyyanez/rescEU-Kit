# Documento 1. Análisis y Requisitos (ERS — IEEE 830) — rescEU-Kit

> **Proyecto:** rescEU-Kit — Plataforma de Comercio Electrónico y Resiliencia Humanitaria  
> **Subtítulo:** Prepárate para las próximas 72 horas  
> **Evaluación:** E2 — UF2406 (Certificado IFCD0210)  
> **Aviso académico:** Proyecto educativo de demostración. No constituye un servicio oficial de Protección Civil ni de la Unión Europea; los pedidos y pagos son simulados.

---

## 1. Descripción del Proyecto

**rescEU-Kit** es una aplicación web desarrollada con Python 3.12 y Django 5.2 que permite a los ciudadanos calcular de manera orientativa los suministros de agua potable y energía calórica necesarios para afrontar una emergencia durante 72 horas, explorar un catálogo segmentado de kits de ejemplo, simular un pedido con validación estricta de existencias, descargar una ficha familiar personalizada en formato PDF y simular un panel administrativo de reserva de stock ante una Alerta Roja.

## 2. Problema que se Pretende Resolver

Ante cortes eléctricos prolongados, temporales o interrupciones de suministro, muchas familias desconocen cuánta agua o alimento básico necesitan para tres días y realizan compras impulsivas o desorganizadas. Al mismo tiempo, desde el punto de vista técnico de aprendizaje en ingeniería del software, se requiere modelar un sistema que impida vender inventario reservado o inexistente mediante transacciones ACID y control administrativo protegido.

## 3. Objetivos

- Facilitar una **calculadora 72h** clara y sin factores inventados por edad (`3 L/persona/día × 3 días` y `2.000 kcal/persona/día × 3 días`).
- Presentar un **catálogo segmentado** en las cuatro categorías obligatorias con búsqueda, filtros y comparador.
- Garantizar la **integridad transaccional** del carrito y del checkout simulado, excluyendo de la venta cualquier unidad reservada para Protección Civil.
- Permitir la **gestión protegida de stock y Alerta Roja simulada** con registro de auditoría.
- Generar una **Ficha de Resiliencia Familiar en PDF** descargable mediante ReportLab.
- Proteger los datos personales de prueba en reposo mediante **cifrado real Fernet** (RGPD) y mantener la aplicación accesible (WCAG 2.1 AA).

## 4. Alcance

- **Incluido:** Calculadora 72h, catálogo de 4 categorías, comparador, carrito en sesión, checkout simulado sin pasarela real, descarga de PDF, panel administrativo `/panel-alerta/`, registro/login estándar de Django, centro educativo, test de preparación, checklist imprimible, pruebas `pytest` y despliegue preparado para Render.
- **Excluido:** Cobros reales (Stripe, PayPal), envíos logísticos reales, integración con organismos oficiales reales y diagnósticos médicos o nutricionales individualizados.

## 5. Actores del Sistema

| Actor | Descripción | Funciones principales |
| :--- | :--- | :--- |
| **Ciudadano / Visitante** | Usuario anónimo que accede a la web educativa. | Usar calculadora 72h, explorar catálogo, usar carrito y checkout simulado, descargar ficha PDF, consultar guías y checklist. |
| **Usuario Registrado** | Ciudadano con cuenta estándar de Django. | Todas las anteriores más historial de cálculos 72h, historial de pedidos simulados y borrado de sus datos de prueba. |
| **Administrador (Staff)** | Usuario autorizado (`is_staff=True`). | Acceder a `/panel-alerta/`, reservar stock para Protección Civil, ajustar existencias, activar/desactivar Alerta Roja simulada y consultar auditoría. |

---

## 6. Especificación de Requisitos (Estructura inspirada en IEEE 830)

### 6.1 Requisitos Funcionales (RF-01 a RF-05)

| ID | Nombre | Descripción |
| :--- | :--- | :--- |
| **RF-01** | **Calculadora de Necesidades 72h** | Solicita adultos, niños y personas mayores (enteros ≥ 0 y suma ≥ 1). Aplica `agua = total × 3 × 3` y `calorías = total × 2000 × 3`. Muestra desglose, gráfico simple, recomendación de kits y opción de guardar en la ficha familiar. |
| **RF-02** | **Catálogo Segmentado de Kits** | Presenta las categorías *Kit 72h Familiar*, *Kit Médico/Trauma*, *Kit Blackout Energético* y *Mochila de Evacuación Rápida "Go Bag"*, con descripción, contenido orientativo, precio ficticio, stock total/reservado/disponible, ficha individual, filtros, buscador y comparador. |
| **RF-03** | **Carrito y Checkout Simulado** | Permite añadir, modificar y eliminar kits, revisar totales, validar existencias disponibles y confirmar un pedido ficticio con identificador único dentro de una transacción atómica, excluyendo el stock reservado. |
| **RF-04** | **Bloqueo de Stock por Alerta Roja** | Panel protegido (`is_staff`) para consultar stock, reservar/modificar unidades para Protección Civil, activar/desactivar Alerta Roja simulada, bloquear venta civil de stock reservado o bloqueado y registrar operaciones en auditoría. |
| **RF-05** | **Ficha de Resiliencia en PDF** | Genera con ReportLab un archivo PDF válido y descargable con título, fecha, integrantes de la familia, agua y calorías calculadas, kits seleccionados, checklist, recomendaciones prudentes y aviso académico. |

### 6.2 Requisitos No Funcionales (RNF-01 a RNF-04)

| ID | Categoría | Especificación |
| :--- | :--- | :--- |
| **RNF-01** | **Rendimiento** | Diseño ligero sin dependencias CDN bloqueantes para favorecer tiempos de carga reducidos en conexiones lentas. Se documentan las mediciones locales y limitaciones de simulación 3G en la Memoria Técnica. |
| **RNF-02** | **Accesibilidad (WCAG 2.1 AA)** | HTML5 semántico, enlace de salto, foco visible, etiquetas `<label>`, atributos `aria-live`/`aria-pressed`, diseño responsive y conmutador de modo alto contraste persistente. |
| **RNF-03** | **Fiabilidad Transaccional** | Uso de `@transaction.atomic` y `select_for_update()` ordenado por ID para prevenir condiciones de carrera y ventas de stock inexistente o reservado. |
| **RNF-04** | **Privacidad y RGPD** | Cifrado real en reposo con `cryptography.fernet.Fernet` usando clave externa por variable de entorno (`RESCEU_ENCRYPTION_KEY`), sin datos personales en logs y con opción de borrado de datos de prueba. |

---

## 7. Cinco Historias de Usuario (Criterios INVEST) y Criterios de Aceptación (Gherkin)

Todas las historias cumplen los criterios **INVEST** (*Independent, Negotiable, Valuable, Estimable, Small, Testable*).

### HU-01: Cálculo de suministros familiares para 72 horas (`RF-01`)
**Como** ciudadano responsable de un hogar, **quiero** introducir el número de adultos, niños y personas mayores en la calculadora **para** obtener el cálculo orientativo de agua y calorías para 72 horas.

```gherkin
Escenario: Cálculo estándar para familia de cuatro personas
  Dado que el usuario accede a la página de la Calculadora 72h
  Cuando introduce 2 adultos, 1 niño y 1 persona mayor y pulsa calcular
  Entonces el sistema muestra exactamente 36 litros de agua potable
  Y muestra 24.000 kcal de energía alimentaria para 3 días
  Y aclara que el cálculo es académico y orientativo

Escenario: Rechazo de valores negativos o cero personas
  Dado que el usuario accede a la Calculadora 72h
  Cuando introduce un valor negativo o 0 personas en total
  Entonces el sistema rechaza el cálculo con CantidadInvalidaError y un mensaje claro
```

### HU-02: Exploración y filtrado del catálogo segmentado (`RF-02`)
**Como** visitante de rescEU-Kit, **quiero** filtrar el catálogo por las cuatro categorías y buscar por texto **para** encontrar rápidamente el kit adecuado y ver su stock disponible real.

```gherkin
Escenario: Filtrado por categoría Kit Médico/Trauma
  Dado que existen kits cargados en las cuatro categorías obligatorias
  Cuando el usuario selecciona la categoría "Kit Médico/Trauma" en el catálogo
  Entonces se muestran únicamente los kits de esa categoría con su stock disponible real
```

### HU-03: Carrito y checkout simulado sin venta de stock reservado (`RF-03`, `RNF-03`)
**Como** comprador simulado, **quiero** añadir kits disponibles al carrito y confirmar mi pedido **para** completar la simulación sin posibilidad de adquirir unidades reservadas o agotadas.

```gherkin
Escenario: Intento de compra superior al stock disponible tras reserva
  Dado un kit con 14 unidades de stock total y 12 unidades reservadas para Protección Civil
  Cuando el usuario intenta confirmar un pedido simulado de 3 unidades
  Entonces el sistema lanza StockInsuficienteError indicando que solo hay 2 disponibles
  Y no crea el pedido ni modifica el stock en base de datos
```

### HU-04: Panel protegido de reserva y Alerta Roja simulada (`RF-04`)
**Como** administrador autorizado, **quiero** reservar unidades y activar una Alerta Roja simulada desde un panel protegido **para** impedir la venta civil de existencias críticas y auditar cada cambio.

```gherkin
Escenario: Bloqueo de acceso a usuarios sin permisos de administración
  Dado un usuario autenticado con is_staff=False
  Cuando intenta acceder a /panel-alerta/
  Entonces el sistema deniega el acceso devolviendo HTTP 403 Forbidden

Escenario: Activación de Alerta Roja simulada
  Dado un administrador autenticado en /panel-alerta/
  Cuando activa la Alerta Roja simulada bloqueando los kits
  Entonces el intento de checkout civil lanza AlertaRojaActivaError
  Y queda registrada la operación en RegistroInventario y en el log del sistema
```

### HU-05: Descarga de Ficha de Resiliencia Familiar en PDF (`RF-05`)
**Como** ciudadano que finaliza un pedido simulado, **quiero** descargar mi Ficha de Resiliencia en PDF **para** conservar el resumen familiar, los kits y la checklist offline.

```gherkin
Escenario: Generación y descarga válida del PDF tras confirmar pedido
  Dado que el usuario ha confirmado un pedido simulado vinculado a su cálculo de 4 personas
  Cuando solicita descargar la Ficha de Resiliencia PDF
  Entonces el servidor responde HTTP 200 con tipo application/pdf
  Y el archivo comienza con la cabecera binaria %PDF e incluye los datos del pedido y el aviso académico
```

---

## 8. Matriz de Trazabilidad (Requisitos ↔ Implementación ↔ Pruebas)

| Requisito | Historia | Implementación (Módulos / Vistas) | Pruebas Automatizadas (`tests/`) |
| :--- | :--- | :--- | :--- |
| **RF-01** | HU-01 | `app/services/calculadora_service.py`, `app/views/public_views.py`, `app/templates/app/calculadora.html`, `app/static/app/js/main.js` | `test_calculadora.py` (`test_calculo_agua_una_persona`, `test_calculo_agua_y_calorias_familia`, `test_rechazo_cantidades_negativas_o_invalidas` [5 casos], `test_vista_calculadora_calcula_y_guarda_en_sesion`) |
| **RF-02** | HU-02 | `app/models/catalogo.py`, `app/services/catalogo_service.py`, `app/views/catalogo_views.py`, `app/management/commands/seed_kits.py` | `test_catalogo.py` (`test_catalogo_cuatro_categorias_y_seed_idempotente`, `test_producto_con_stock_disponible`, `test_producto_sin_stock_disponible`, `test_filtros_catalogo_categoria_y_busqueda`) |
| **RF-03** | HU-03 | `app/models/pedidos.py`, `app/services/carrito_service.py`, `app/services/pedido_service.py`, `app/views/carrito_views.py` | `test_carrito_checkout.py` (6 pruebas cubriendo añadir, modificar, eliminar, límite de stock, confirmación y rollback ACID) + `test_flujo_completo_checkout_web_y_descarga_pdf` |
| **RF-04** | HU-04 | `app/models/alertas.py`, `app/services/alerta_service.py`, `app/views/admin_panel_views.py` | `test_alerta_roja.py` (6 pruebas cubriendo bloqueo alerta, impedimento de venta de stock reservado, límites, auditoría, acceso staff y conmutación HTTP) |
| **RF-05** | HU-05 | `app/services/pdf_service.py`, `app/views/carrito_views.py` (`descargar_pdf_view`) | `test_pdf.py` (3 pruebas: generación válida ReportLab, acceso protegido por sesión y descarga tras flujo completo de checkout web) |
| **RNF-01..04 & UD7** | HU-03..05 | `app/services/seguridad_service.py`, `app/services/logging_service.py`, `app/exceptions/errores.py`, `app/static/app/css/styles.css` | `test_seguridad_excepciones.py` (3 pruebas: jerarquía `RescEUError`, cifrado Fernet sin texto plano ni PII en logs y borrado RGPD). *Nota: `RNF-01` (3G/satélite) y auditoría formal `RNF-02` (WCAG 2.1 AA) pendientes de medición específica en producción.* |
