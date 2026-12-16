# Documento 4. Tablero Kanban — rescEU-Kit

> **Tablero real en GitHub Projects:** https://github.com/users/Estefyyanez/projects/3  
> **Repositorio en GitHub:** https://github.com/Estefyyanez/rescEU-Kit  
> **Aplicación en producción:** https://resceu-kit.onrender.com  
> **Evidencia visual en el proyecto:** `rescEU-Kit_Kanban.png`

El flujo de trabajo se organiza en el tablero oficial de GitHub Projects (`rescEU-Kit - Planificación Scrum y Kanban`) con las cuatro columnas obligatorias: **Backlog**, **To do**, **In progress** y **Done**.

---

## 1. Estado del Tablero en GitHub Projects (12 Tarjetas Reales)

*(Estado fiel según el tablero publicado en GitHub Projects y su captura `rescEU-Kit_Kanban.png`, conservando los identificadores reales `#2` a `#14` y sus estimaciones en puntos).*

| Backlog *(2 tarjetas · 10 PH)* | To do *(1 tarjeta · 2 PH)* | In progress *(1 tarjeta · 5 PH)* | Done *(8 tarjetas · 30 PH)* |
| :--- | :--- | :--- | :--- |
| **`rescEU-Kit #11`** — **T-01** — Diseño de diagramas UML *(5 PH)* | **`rescEU-Kit #4`** — **HU-03** — Modo de alto contraste y navegación accesible *(2 PH)* | **`rescEU-Kit #13`** — **T-03** — Pruebas automatizadas con pytest *(5 PH)* | **`rescEU-Kit #2`** — **HU-01** — Calculadora de necesidades para 72 horas *(3 PH)* |
| **`rescEU-Kit #12`** — **T-02** — Especificación de requisitos y trazabilidad *(5 PH)* | | | **`rescEU-Kit #3`** — **HU-02** — Catálogo de kits de emergencia *(3 PH)* |
| | | | **`rescEU-Kit #5`** — **HU-04** — Carrito con validación de stock *(5 PH)* |
| | | | **`rescEU-Kit #6`** — **HU-05** — Checkout simulado y confirmación del pedido *(5 PH)* |
| | | | **`rescEU-Kit #7`** — **HU-06** — Activación y desactivación de alerta roja *(5 PH)* |
| | | | **`rescEU-Kit #8`** — **HU-07** — Gestión y control del inventario *(3 PH)* |
| | | | **`rescEU-Kit #10`** — **HU-08** — Generación del justificante PDF del pedido *(3 PH)* |
| | | | **`rescEU-Kit #14`** — **T-04** — Documentación y despliegue de rescEU-Kit *(3 PH)* |

---

## 2. Contraste entre el Tablero Kanban y el Estado Técnico en `main`

Para no alterar ni inventar estados del tablero real, se deja constancia del contraste objetivo a fecha **16/12/2026**:

- **Tarjetas ya en `Done` (8 tarjetas, 30 PH):** `HU-01 (#2)`, `HU-02 (#3)`, `HU-04 (#5)`, `HU-05 (#6)`, `HU-06 (#7)`, `HU-07 (#8)`, `HU-08 (#10)` y `T-04 (#14)` están implementadas y publicadas tanto en GitHub (`main`, commit `ed8f9dd` / PR #1) como en Render (`https://resceu-kit.onrender.com`).
- **Tarjetas pendientes de mover en la interfaz de GitHub Projects aunque su trabajo ya existe en el repositorio:**
  - **`HU-03 (#4)` (`To do`):** El modo de alto contraste (`body.high-contrast` en `styles.css` y `#btn-high-contrast` en `main.js` / `base.html`) y la navegación con teclado están implementados en el repositorio; falta únicamente auditoría WCAG 2.1 AA externa formal.
  - **`T-01 (#11)` (`Backlog`):** Los 3 diagramas UML (casos de uso, clases y secuencia) están redactados en `docs/uml/*.puml` y `docs/02_modelado_uml.md`.
  - **`T-02 (#12)` (`Backlog`):** La especificación ERS, 5 historias INVEST con Gherkin y la matriz de trazabilidad están en `docs/01_analisis_y_requisitos.md`.
  - **`T-03 (#13)` (`In progress`):** La suite automatizada en `tests/` supera el mínimo de 8 pruebas y pasa al 100% con `pytest`.

*(Nota: Si actualizas manualmente esas tarjetas en https://github.com/users/Estefyyanez/projects/3 tras finalizar la revisión, el tablero visual coincidirá al 100% con el estado del repositorio).*
