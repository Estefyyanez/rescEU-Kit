# Día 1 — Product Backlog Inicial (rescEU-Kit)

> **Escala de estimación (Fibonacci):** `1`, `2`, `3`, `5`, `8` puntos de historia (PH).

| ID | Historia de Usuario | Requisito | Sprint | Prioridad | PH |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **HU-01** | **Como** ciudadano, **quiero** calcular el agua (3 L/persona/día) y calorías (2.000 kcal/persona/día) para 3 días indicando adultos, niños y mayores **para** conocer las necesidades de mi hogar. | `RF-01` | Sprint 1 | Alta (Must) | 5 |
| **HU-02** | **Como** visitante, **quiero** explorar un catálogo con las 4 categorías obligatorias, filtros y buscador **para** consultar cada kit y su stock disponible. | `RF-02` | Sprint 1 | Alta (Must) | 3 |
| **HU-03** | **Como** usuario con baja visión o navegando con teclado, **quiero** activar el modo de alto contraste y usar etiquetas accesibles **para** operar la web sin barreras. | `RNF-02` | Sprint 1 | Alta (Must) | 2 |
| **HU-04** | **Como** comprador simulado, **quiero** añadir kits al carrito, modificar cantidades y eliminar artículos **para** preparar mi pedido sin superar el stock disponible. | `RF-03` | Sprint 2 | Alta (Must) | 5 |
| **HU-05** | **Como** comprador simulado, **quiero** confirmar un pedido mediante una transacción ACID con datos cifrados en reposo **para** evitar la venta de stock inexistente y proteger la privacidad. | `RF-03`, `RNF-03`, `RNF-04` | Sprint 2 | Alta (Must) | 8 |
| **HU-06** | **Como** ciudadano que confirma su pedido simulado, **quiero** descargar una Ficha de Resiliencia en PDF **para** guardar mi resumen familiar y checklist offline. | `RF-05` | Sprint 2 | Media (Should) | 3 |
| **HU-07** | **Como** administrador autorizado, **quiero** reservar unidades para Protección Civil y activar/desactivar una Alerta Roja simulada **para** impedir la venta civil de existencias bloqueadas. | `RF-04` | Sprint 3 | Alta (Must) | 5 |
| **HU-08** | **Como** responsable técnico, **quiero** contar con excepciones propias, logging estructurado y suite `pytest` **para** garantizar la calidad y trazabilidad del sistema. | `UD6`, `UD7` | Sprint 3 | Alta (Must) | 5 |
| **HU-09** | **Como** estudiante/visitante, **quiero** disponer de un test de preparación, checklist imprimible, centro educativo y área de usuario **para** reforzar el aprendizaje práctico. | Extras 1-4 | Sprint 3 | Baja (Could) | 3 |

---

> **Actualización histórica (16/12/2026):** Este documento conserva el *Product Backlog* inicial redactado en el Día 1. En el tablero definitivo de [GitHub Projects](https://github.com/users/Estefyyanez/projects/3), el backlog se consolidó en 8 historias (`HU-01` a `HU-08`, con `HU-06` alerta roja, `HU-07` control de inventario y `HU-08` justificante PDF) más 4 tareas técnicas (`T-01` a `T-04`), manteniendo las funcionalidades adicionales (`HU-09`) integradas en la aplicación. La equivalencia completa puede consultarse en [docs/03_planificacion_scrum.md](../03_planificacion_scrum.md).
