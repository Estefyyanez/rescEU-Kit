# Documento 3. Planificación Ágil con Scrum — rescEU-Kit

> **Repositorio GitHub:** https://github.com/Estefyyanez/rescEU-Kit  
> **Tablero Kanban en GitHub Projects:** https://github.com/users/Estefyyanez/projects/3  
> **Aplicación publicada en Render:** https://resceu-kit.onrender.com

## 1. Justificación de Scrum frente al Modelo en Cascada

**Scrum** se adapta mejor que el modelo en **Cascada** porque permite entregar valor funcional desde el primer Sprint, validar las fórmulas de la calculadora y el catálogo de forma temprana, incorporar ajustes de interfaz y maquetación (como la mejora visual de la rama `mejora-visual-pdf` / PR #1) sin rehacer fases cerradas, y verificar continuamente la calidad mediante `pytest`.

| Aspecto | Cascada | Scrum en rescEU-Kit |
| :--- | :--- | :--- |
| **Entregas** | Única entrega al final. | Tres incrementos funcionales (uno por Sprint) y mejora continua en `main`. |
| **Gestión de riesgos** | Se prueban las transacciones y el PDF al final. | Se validan por bloques con pruebas automáticas desde cada incremento. |
| **Aprendizaje** | Menor retroalimentación intermedia. | Revisión y mejora continua en cada Sprint. |

---

## 2. Ciclo de Vida y Roles Scrum

- **Product Owner (PO):** Define prioridades, criterios de aceptación y valida los requisitos de la evaluación E2 (`RF-01` a `RF-05` y `RNF-01` a `RNF-04`).
- **Scrum Master (SM):** Facilita el ritmo de Sprints, coordina el tablero Kanban en [GitHub Projects](https://github.com/users/Estefyyanez/projects/3), cuida las buenas prácticas (arquitectura en 3 capas, PEP 8) y elimina bloqueos técnicos.
- **Equipo de Desarrollo:** Diseña, programa en Django/Python, redacta pruebas con `pytest` y elabora la documentación técnica.

---

## 3. Reconciliación del Backlog Inicial vs. Tablero Real de GitHub Projects

Al comparar la planificación inicial del Día 1 (9 historias `HU-01` a `HU-09`) con el tablero definitivo creado en [GitHub Projects](https://github.com/users/Estefyyanez/projects/3) (`rescEU-Kit - Planificación Scrum y Kanban`), se detectaron y documentan las siguientes diferencias para mantener una trazabilidad exacta:

1. **Separación entre Historias de Usuario y Tareas Técnicas:** En la planificación inicial se incluyeron pruebas, logging y documentación como `HU-08` y extras como `HU-09`. En el tablero real de GitHub Projects el trabajo quedó organizado en **8 Historias de Usuario (`HU-01` a `HU-08`)** y **4 Tareas Técnicas (`T-01` a `T-04`)**, sumando **12 tarjetas reales** (`rescEU-Kit #2` a `#8` y `#10` a `#14`; el identificador `#9` no figura en el tablero).
2. **Reasignación de códigos `HU-06`, `HU-07` y `HU-08`:**
   - En el backlog inicial del Día 1: `HU-06` era el PDF, `HU-07` era el Panel de Alerta Roja y `HU-08` era Excepciones/logging/pytest.
   - En GitHub Projects: **`HU-06 (#7)`** es *Activación y desactivación de alerta roja*, **`HU-07 (#8)`** es *Gestión y control del inventario* y **`HU-08 (#10)`** es *Generación del justificante PDF del pedido*; mientras que las pruebas automatizadas pasaron a la tarea técnica **`T-03 (#13)`**.
3. **Ajuste de estimaciones (Fibonacci `1, 2, 3, 5, 8`):** En GitHub Projects se reestimaron `HU-01` (de `5` a `3`), `HU-05` (de `8` a `5`) y se asignaron puntos a `T-01..T-04` (`5, 5, 5, 3`), totalizando **47 puntos** en el tablero (`30` en *Done*, `5` en *In progress*, `2` en *To do*, `10` en *Backlog*).
4. **Funcionalidades adicionales (`HU-09` del backlog inicial):** El test de preparación, checklist interactivo, centro de emergencias y área de usuario se implementaron en la aplicación como mejoras adicionales (Fase E), aunque no tienen tarjeta separada en el tablero de GitHub Projects.

---

## 4. Matriz Unificada de Trazabilidad Scrum (GitHub Projects ↔ Requisitos ↔ Sprints)

| Issue GitHub | Código Kanban | Título real en GitHub Projects | Ref. Backlog Día 1 | Requisitos | Sprint | Puntos (GitHub) | Estado en Tablero GitHub* |
| :--- | :---: | :--- | :---: | :--- | :---: | :---: | :--- |
| `rescEU-Kit #2` | **HU-01** | Calculadora de necesidades para 72 horas | `HU-01` | `RF-01` | Sprint 1 | 3 | `Done` |
| `rescEU-Kit #3` | **HU-02** | Catálogo de kits de emergencia | `HU-02` | `RF-02` | Sprint 1 | 3 | `Done` |
| `rescEU-Kit #4` | **HU-03** | Modo de alto contraste y navegación accesible | `HU-03` | `RNF-02` | Sprint 1 | 2 | `To do` *(código en `main`)* |
| `rescEU-Kit #5` | **HU-04** | Carrito con validación de stock | `HU-04` | `RF-03` | Sprint 2 | 5 | `Done` |
| `rescEU-Kit #6` | **HU-05** | Checkout simulado y confirmación del pedido | `HU-05` | `RF-03`, `RNF-03`, `RNF-04` | Sprint 2 | 5 | `Done` |
| `rescEU-Kit #7` | **HU-06** | Activación y desactivación de alerta roja | `HU-07` | `RF-04` | Sprint 3 | 5 | `Done` |
| `rescEU-Kit #8` | **HU-07** | Gestión y control del inventario | `HU-07` | `RF-04` | Sprint 3 | 3 | `Done` |
| `rescEU-Kit #10` | **HU-08** | Generación del justificante PDF del pedido | `HU-06` | `RF-05` | Sprint 2 | 3 | `Done` |
| `rescEU-Kit #11` | **T-01** | Diseño de diagramas UML | `T-02` (doc) | `UD3` | Sprint 1 / 3 | 5 | `Backlog` *(diagramas en `docs/uml/`)* |
| `rescEU-Kit #12` | **T-02** | Especificación de requisitos y trazabilidad | `T-03` (doc) | `UD2` | Sprint 1 / 3 | 5 | `Backlog` *(ERS en `docs/01_*.md`)* |
| `rescEU-Kit #13` | **T-03** | Pruebas automatizadas con pytest | `HU-08` | `UD6`, `UD7` | Sprint 3 | 5 | `In progress` *(30 pruebas pasando)* |
| `rescEU-Kit #14` | **T-04** | Documentación y despliegue de rescEU-Kit | `T-01`..`T-03` | `UD8` | Sprint 3 | 3 | `Done` |

*\*Nota de transparencia: la columna "Estado en Tablero GitHub" refleja fielmente la última captura disponible del tablero (`rescEU-Kit_Kanban.png`), indicando entre paréntesis la evidencia ya implementada en el repositorio cuando la tarjeta aún no se ha movido en la interfaz de GitHub Projects.*

---

## 5. Plan de Tres Sprints (Sprint Backlog e Incrementos)

### Sprint 1 — Catálogo básico y Calculadora 72 horas (MVP)
- **Objetivo:** Contar con una web navegable que calcule agua y calorías para 72h y muestre los cuatro kits iniciales.
- **Elementos asociados:** `HU-01 (#2)`, `HU-02 (#3)`, `HU-03 (#4)` + comando idempotente `seed_kits`.
- **Incremento:** Página principal, calculadora interactiva en vivo y catálogo segmentado con filtros.

### Sprint 2 — Carrito, Checkout simulado, Reserva de stock y PDF
- **Objetivo:** Completar el flujo transaccional de solicitud simulada protegiendo el inventario y generando la Ficha PDF.
- **Elementos asociados:** `HU-04 (#5)`, `HU-05 (#6)`, `HU-08 (#10)`.
- **Incremento:** Carrito en sesión, checkout con transacciones ACID (`select_for_update`), cifrado Fernet y descarga de la Ficha de preparación familiar en PDF.

### Sprint 3 — Panel de alertas, Auditoría de logs, Calidad y Despliegue
- **Objetivo:** Asegurar el control de inventario y Alerta Roja simulada, auditar eventos, ejecutar las pruebas automatizadas y publicar la plataforma.
- **Elementos asociados:** `HU-06 (#7)`, `HU-07 (#8)`, `T-01 (#11)`, `T-02 (#12)`, `T-03 (#13)`, `T-04 (#14)` + mejoras didácticas adicionales (extras).
- **Incremento:** Panel `/panel-alerta/`, excepciones propias, `logs/resceu_sistema.log`, suite `pytest`, documentación completa, publicación en GitHub y despliegue operativo en Render con Neon PostgreSQL.

---

## 6. Definition of Done (DoD), Validación y Revisión

Una historia o tarea se considera completada técnicamente cuando:
1. Respeta la separación en 3 capas (`models`, `services`, `views/templates`) y estilo PEP 8 (`flake8`).
2. Incluye docstrings y manejo limpio de excepciones personalizadas (`RescEUError`).
3. Dispone de pruebas automatizadas en `tests/` aprobadas con `pytest`.
4. No expone credenciales ni datos personales en el repositorio ni en logs.
5. Ha sido verificada tras los cambios y reflejada en la documentación del proyecto.
