# Documento 7. Guion de Presentación (3–5 min) y Matriz de Cumplimiento — rescEU-Kit

> **Aplicación publicada:** https://resceu-kit.onrender.com  
> **Repositorio GitHub:** https://github.com/Estefyyanez/rescEU-Kit  
> **Tablero Kanban:** https://github.com/users/Estefyyanez/projects/3

## 1. Guion de Demostración para Pedro (en primera persona)

> *"Hola Pedro, hoy te presento **rescEU-Kit**, mi proyecto de evaluación E2 para la UF2406, con el lema 'Prepárate para las próximas 72 horas'. Está publicado en Render conectado a PostgreSQL en Neon y al repositorio en GitHub, aclarando siempre que es un prototipo formativo y no un servicio oficial ni una tienda con cobros reales."*

1. **¿Qué problema resuelve rescEU-Kit?**  
   *"Muchas familias no saben qué cantidad básica de agua o comida necesitarían si hubiera un apagón prolongado o una emergencia de tres días. rescEU-Kit ayuda a calcular esas raciones de forma sencilla, consultar kits orientativos y simular la gestión de inventario evitando que se venda stock reservado."*

2. **¿Por qué elegí Scrum?**  
   *"Porque en lugar de esperar al final como en cascada, Scrum me permitió ir construyendo por Sprints y organizarlo en un tablero Kanban real en GitHub Projects: primero la base visual, la calculadora y el catálogo; después el carrito, las transacciones seguras y el PDF; y por último el panel de alertas, el logging, las pruebas y mejoras visuales en PR #1."*

3. **¿Cómo funciona la calculadora?**  
   *"En la Calculadora de necesidades para 72 horas introducimos adultos, niños y personas mayores. La aplicación valida que no haya números negativos ni cero personas y aplica exactamente 3 litros de agua por persona y día durante 3 días, y 2.000 kilocalorías por persona y día durante 3 días —sin inventar factores por edad—. Por ejemplo, para 4 personas calcula 36 litros y 24.000 kcal, recomienda kits y permite guardar el resultado en la ficha familiar."*

4. **¿Cómo funcionan el catálogo y el carrito?**  
   *"El catálogo tiene las cuatro categorías obligatorias: Kit 72h Familiar, Kit Médico/Trauma, Kit Blackout Energético y Mochila Go Bag, con buscador, filtros y comparador. Desde la ficha o el catálogo se pueden añadir unidades a Mi carrito, modificar cantidades o eliminarlas, comprobando siempre que no superen el stock disponible."*

5. **¿Cómo se controla el stock y la Alerta Roja?**  
   *"Cuando se confirma la solicitud simulada, el servicio usa una transacción atómica de Django con bloqueo de filas (`select_for_update`) para que no se pueda vender stock inexistente ni el stock reservado. Además, solo un usuario administrador (`is_staff`) puede entrar en `/panel-alerta/` (Gestión de alertas) para reservar unidades, activar el simulacro de Alerta Roja y dejar todo registrado en el historial y en los logs."*

6. **¿Cómo se genera el PDF?**  
   *"Al completar la solicitud de ejemplo, aparece la confirmación con el código de referencia y un botón para descargar la 'Ficha de preparación familiar — 72 horas', generada dinámicamente en binario PDF con ReportLab usando los datos del cálculo, los kits seleccionados, la checklist y las recomendaciones."*

7. **¿Qué pruebas se han realizado?**  
   *"He creado una batería de pruebas automatizadas con `pytest` y `pytest-django` (30 casos pasando al 100%) que comprueba los cálculos, el rechazo de cantidades negativas, las cuatro categorías, las operaciones del carrito, el flujo completo hasta la descarga del PDF, el rollback transaccional, el bloqueo por Alerta Roja, el acceso restringido al panel, el cifrado Fernet RGPD y el borrado de datos de prueba."*

8. **¿Qué tecnologías se han utilizado?**  
   *"Python 3.12, Django 5.2, SQLite en desarrollo local y PostgreSQL en Neon para producción en Render con `dj-database-url`, WhiteNoise y Gunicorn, ReportLab para el PDF, `cryptography` (Fernet) para cifrar datos personales en reposo, y HTML5, CSS3 accesible con modo alto contraste y JavaScript."*

9. **¿Qué funcionalidades adicionales he desarrollado?**  
   *"Además de los mínimos obligatorios, añadí un comparador de kits, un test rápido de preparación, una checklist interactiva e imprimible vinculada al PDF, un centro educativo de emergencias y un área de usuario con registro, historial de solicitudes y borrado de datos de prueba."*

---

## 2. Tabla de Cumplimiento frente a los Criterios de Evaluación de Pedro

*(Nota: esta tabla refleja evidencias técnicas del proyecto y su estado real de verificación, sin asignar puntuación oficial.)*

| Criterio de evaluación | Requisito asociado | Archivo o funcionalidad que lo demuestra | Evidencia disponible | Estado |
| :--- | :--- | :--- | :--- | :--- |
| **1. Ingeniería y requisitos (15 pts)** | RF-01..05, RNF-01..04, INVEST, Gherkin, RTM | [docs/01_analisis_y_requisitos.md](./01_analisis_y_requisitos.md), [docs/03_planificacion_scrum.md](./03_planificacion_scrum.md), [docs/04_tablero_kanban.md](./04_tablero_kanban.md) | ERS, 5 historias INVEST con Gherkin, matriz de trazabilidad y tablero real en GitHub Projects (`#2..#14`) | Completado *(pendiente mover 4 tarjetas en GitHub Projects)* |
| **2. Modelado UML (15 pts)** | Casos de uso, Clases, Secuencia | [docs/02_modelado_uml.md](./02_modelado_uml.md) y `docs/uml/*.puml` | 3 diagramas PlantUML y Mermaid coherentes con `app/models/` | Completado |
| **3. Implementación web y GUI (20 pts)** | Web Django, Calculadora, Catálogo, Carrito, Alerta, PDF, RNF-01, RNF-02 | `app/views/`, `app/templates/`, `app/static/app/css/styles.css`, `app/static/app/js/main.js`, `app/services/pdf_service.py` | Verificado en local y portada HTTP 200 en `https://resceu-kit.onrender.com`; PDF corregido sin solapes (`4161 bytes`). *Limitación:* sin medición 3G/satélite (`RNF-01`) ni auditoría formal WCAG 2.1 AA (`RNF-02`). | Completado con limitaciones documentadas en RNF-01 y RNF-02 |
| **4. Calidad del código (15 pts)** | 3 capas, PEP 8, docstrings, sin duplicación | `app/models/`, `app/services/`, `app/views/` | Separación estricta en 3 capas, docstrings y `flake8` ejecutado sin errores | Completado |
| **5. Testing con pytest (15 pts)** | Mínimo 8 pruebas (30 casos ejecutados) | `tests/test_*.py` | `pytest`: **30 passed** cubriendo cálculos, errores, rollback ACID, Alerta Roja, PDF, RGPD y flujos HTTP | Completado |
| **6. Excepciones y logging (10 pts)** | Excepciones propias y registro en log | `app/exceptions/errores.py`, `app/services/logging_service.py`, `config/settings.py` | Jerarquía `RescEUError` probada y `logs/resceu_sistema.log` generado con trazas sin PII | Completado |
| **7. Documentación y entrega (10 pts)** | README, Manual, Memoria, Día 1, GitHub y Render | [README.md](../README.md), [docs/05_manual_usuario.md](./05_manual_usuario.md), [docs/06_memoria_tecnica.md](./06_memoria_tecnica.md), `docs/dia_1/` | Documentación actualizada, repositorio en GitHub, tablero Kanban y despliegue público en Render + Neon | Completado |
