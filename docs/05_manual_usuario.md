# Documento 5. Manual de Usuario — rescEU-Kit

> **Aviso importante:** rescEU-Kit es un proyecto académico de demostración. No constituye un servicio oficial de Protección Civil ni de la Unión Europea. Los pedidos y pagos son simulados.

---

## 1. Cómo abrir la aplicación

- **En local:** Inicia el servidor con `python manage.py runserver` y abre en tu navegador `http://127.0.0.1:8000/`.
- **En producción (Render):** Abre la URL pública asignada al servicio web `rescEU-Kit`.
- En la barra superior dispones del botón **Alto contraste** para mejorar la visibilidad nocturna o con baja visión, y de navegación por teclado (`Tab`, `Enter`, enlace *Saltar al contenido principal*).

## 2. Cómo calcular suministros para 72 horas

1. Pulsa **Calculadora 72h** en el menú superior o el botón **Calcula tu kit** en la portada.
2. Introduce el número de **adultos**, **niños** y **personas mayores** de tu hogar (mínimo 1 persona en total).
3. Verás la actualización inmediata de **agua potable** (`personas × 3 L × 3 días`) y **calorías orientativas** (`personas × 2.000 kcal × 3 días`), junto con una recomendación visual de kits.
4. Pulsa **Incorporar a la ficha familiar** para vincular este resultado a tu próximo pedido simulado y a la Ficha PDF.

## 3. Cómo consultar productos en el catálogo

1. Entra en **Catálogo** desde el menú.
2. Usa el buscador o filtra por cualquiera de las cuatro categorías (*Kit 72h Familiar*, *Kit Médico/Trauma*, *Kit Blackout Energético* y *Mochila de Evacuación Rápida "Go Bag"*).
3. Puedes pulsar **Ficha técnica** para ver el contenido orientativo y el desglose de stock (total, reservado y disponible), o entrar en **Comparador** para verlos lado a lado.

## 4. Cómo utilizar el carrito

1. En cualquier kit con stock disponible, pulsa **Añadir al carrito**.
2. Entra en **Carrito** en la esquina superior derecha para revisar los artículos, actualizar cantidades o eliminar productos.
3. El sistema impide añadir más unidades que el **stock disponible** (las unidades reservadas para Protección Civil no se pueden comprar).

## 5. Cómo completar un pedido simulado

1. Desde el carrito, pulsa **Continuar al checkout simulado**.
2. Rellena los datos orientativos de prueba (nombre/alias y campos opcionales, que se cifran en base de datos) y marca la casilla de confirmación de simulación académica.
3. Pulsa **Confirmar pedido simulado**. El sistema generará un código único (`RESCEU-...`) y mostrará la página de confirmación.

## 6. Cómo descargar la Ficha de Resiliencia en PDF

1. En la pantalla de **Pedido confirmado** (o desde **Mi perfil** → *Mis pedidos simulados* si iniciaste sesión), pulsa **Descargar Ficha de Resiliencia (PDF)**.
2. Se descargará un archivo `.pdf` válido con la fecha, integrantes del hogar, litros de agua, calorías, kits elegidos, checklist de preparación y recomendaciones generales.

## 7. Cómo acceder a las funciones administrativas (Alerta Roja)

1. Inicia sesión en **Entrar** con una cuenta que tenga permisos de administrador (`is_staff=True`).
2. En la barra superior aparecerá el enlace **Panel Alerta** (`/panel-alerta/`).
3. Desde ahí puedes:
   - Consultar los indicadores de stock total, reservado y disponible.
   - Reservar o modificar unidades para Protección Civil en cada kit.
   - Bloquear o desbloquear kits individualmente.
   - Activar o desactivar la **Alerta Roja simulada** global (con diálogo de confirmación).
   - Revisar el historial reciente de operaciones registradas.

## 8. Herramientas didácticas adicionales

- **Centro educativo:** Consejos generales ante apagones, inundaciones, evacuaciones y mochila de emergencia.
- **Test:** Cuestionario rápido para comprobar qué elementos básicos ya tienes preparados.
- **Checklist:** Lista interactiva imprimible que también se incluye en tu Ficha PDF al guardarla.
