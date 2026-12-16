# Documento 5. Manual de Usuario — rescEU-Kit

> **Aviso importante:** rescEU-Kit es un prototipo formativo independiente. No constituye un servicio oficial de Protección Civil ni de la Unión Europea; los pedidos, precios y pagos son simulados sin transacción comercial real.

---

## 1. Cómo abrir la aplicación

- **En producción (Render):** Abre **https://resceu-kit.onrender.com**. *(En plan gratuito, la primera visita tras inactividad puede tardar unos segundos mientras arranca el servidor).*
- **En local:** Inicia el servidor con `python manage.py runserver` y abre en tu navegador `http://127.0.0.1:8000/`.
- En la barra superior dispones del botón **Alto contraste** para mejorar la visibilidad nocturna o con baja visión, y de navegación por teclado (`Tab`, `Enter`, enlace *Saltar al contenido principal*).

## 2. Cómo calcular suministros para 72 horas

1. Pulsa **Calculadora 72h** en el menú superior o el botón **Planificar mi hogar** en la portada.
2. Introduce el número de **adultos**, **niños** y **personas mayores** de tu hogar (mínimo 1 persona en total).
3. Verás la actualización inmediata de **agua potable** (`personas × 3 L × 3 días`) y **calorías orientativas** (`personas × 2.000 kcal × 3 días`), junto con una recomendación visual de kits.
4. Pulsa **Incorporar a la ficha familiar** para vincular este resultado a tu próxima solicitud y a la Ficha PDF.

## 3. Cómo consultar productos en el catálogo

1. Entra en **Catálogo** desde el menú.
2. Usa el buscador o filtra por cualquiera de las cuatro categorías (*Kit 72h Familiar*, *Kit Médico/Trauma*, *Kit Blackout Energético* y *Mochila de Evacuación Rápida "Go Bag"*).
3. Puedes pulsar **Ficha técnica** para ver el contenido orientativo y el desglose de stock (total, reservado y disponible), o entrar en **Comparador** para verlos lado a lado.

## 4. Cómo utilizar Mi carrito

1. En cualquier kit con stock disponible, pulsa **Añadir al carrito**.
2. Entra en **Mi carrito** en la barra superior para revisar los artículos, actualizar cantidades o eliminar productos.
3. El sistema impide añadir más unidades que el **stock disponible** (las unidades reservadas para atención prioritaria/Protección Civil no se pueden adquirir).

## 5. Cómo completar una solicitud simulada

1. Desde **Mi carrito**, pulsa **Continuar a la ficha**.
2. Rellena los datos orientativos de prueba (nombre/alias y campos opcionales ficticios, que se almacenan cifrados en base de datos) y marca la casilla confirmando que no hay pago, compra ni envío real.
3. Pulsa **Confirmar solicitud de ejemplo**. El sistema generará un código único (`RESCEU-...`) y mostrará la página de confirmación.

## 6. Cómo descargar la Ficha de preparación familiar en PDF

1. En la pantalla de confirmación (o desde **Mi perfil** → *Mis pedidos* si iniciaste sesión), pulsa **Descargar ficha familiar (PDF)**.
2. Se descargará un archivo `.pdf` válido titulado *Ficha de preparación familiar — 72 horas* con la fecha, integrantes del hogar, litros de agua, calorías, kits seleccionados, checklist de preparación y recomendaciones generales.

## 7. Cómo acceder a la gestión de alertas administrativas

1. Inicia sesión en **Entrar** con una cuenta que tenga permisos de administrador (`is_staff=True`).
2. En la barra superior aparecerá el enlace **Gestión de alertas** (`/panel-alerta/`).
3. Desde ahí puedes:
   - Consultar los indicadores de stock total, reservado y disponible.
   - Reservar o modificar unidades de reserva prioritaria en cada kit.
   - Bloquear o desbloquear kits individualmente.
   - Activar o desactivar el **simulacro de Alerta Roja** global (claramente identificado como simulación interna y nunca como comunicación oficial).
   - Revisar el historial reciente de operaciones registradas.

## 8. Herramientas educativas adicionales

- **Centro educativo:** Consejos generales ante apagones, inundaciones, evacuaciones y mochila de emergencia, recordando seguir siempre las indicaciones oficiales (112 / Protección Civil).
- **Test:** Cuestionario rápido para comprobar qué elementos básicos ya tienes preparados.
- **Checklist:** Lista interactiva imprimible que también se incluye en tu Ficha PDF al guardarla.
