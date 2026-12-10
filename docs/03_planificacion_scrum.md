# Documento 3. Planificación Ágil con Scrum — rescEU-Kit

## 1. Justificación de Scrum frente al Modelo en Cascada

**Scrum** se adapta mejor que el modelo en **Cascada** porque permite entregar valor funcional desde el primer Sprint, validar las fórmulas de la calculadora y el catálogo con el usuario/profesor de forma temprana, ajustar requisitos o mejoras sin bloquear todo el calendario, y verificar continuamente la calidad mediante `pytest`.

| Aspecto | Cascada | Scrum en rescEU-Kit |
| :--- | :--- | :--- |
| **Entregas** | Única entrega al final. | Tres incrementos funcionales (uno por Sprint). |
| **Gestión de riesgos** | Se prueban las transacciones y el PDF al final. | Se validan por bloques con pruebas automáticas desde cada incremento. |
| **Aprendizaje** | Menor retroalimentación intermedia. | Revisión y mejora continua en cada Sprint. |

---

## 2. Ciclo de Vida y Roles Scrum

- **Product Owner (PO):** Define prioridades, criterios de aceptación y valida los requisitos de la evaluación E2 (`RF-01` a `RF-05` y `RNF-01` a `RNF-04`).
- **Scrum Master (SM):** Facilita el ritmo de Sprints, mantiene el tablero Kanban al día, cuida las buenas prácticas (arquitectura en 3 capas, PEP 8) y elimina bloqueos técnicos.
- **Equipo de Desarrollo:** Diseña, programa en Django/Python, redacta pruebas con `pytest` y elabora la documentación técnica.

---

## 3. Product Backlog Priorizado (9 Historias de Usuario, Puntos Fibonacci)

| ID | Historia de Usuario | Prioridad | Sprint | Esfuerzo (PH) |
| :--- | :--- | :---: | :---: | :---: |
| **HU-01** | Calculadora interactiva 72h (`3 L/p/d`, `2.000 kcal/p/d`) sin coeficientes por edad | Must | Sprint 1 | 5 |
| **HU-02** | Catálogo segmentado en 4 categorías con buscador, filtros y comparador | Must | Sprint 1 | 3 |
| **HU-03** | Interfaz responsive, accesible WCAG 2.1 AA y modo alto contraste | Must | Sprint 1 | 2 |
| **HU-04** | Carrito de compra simulada con control de unidades y verificación de stock | Must | Sprint 2 | 5 |
| **HU-05** | Checkout simulado con transacciones ACID y cifrado RGPD en reposo | Must | Sprint 2 | 8 |
| **HU-06** | Generación y descarga automática de Ficha de Resiliencia en PDF | Should | Sprint 2 | 3 |
| **HU-07** | Panel administrativo protegido de Alerta Roja y reserva de stock | Must | Sprint 3 | 5 |
| **HU-08** | Jerarquía de excepciones, logging sin PII y batería completa `pytest` | Must | Sprint 3 | 5 |
| **HU-09** | Extras didácticos: test de preparación, checklist, centro educativo y perfil | Could | Sprint 3 | 3 |

---

## 4. Plan de Tres Sprints (Sprint Backlog e Incrementos)

### Sprint 1 — Catálogo básico y Calculadora 72 horas (MVP)
- **Objetivo:** Contar con una web navegable que calcule agua y calorías para 72h y muestre los cuatro kits iniciales.
- **Sprint Backlog:** `HU-01`, `HU-02`, `HU-03` + comando idempotente `seed_kits`.
- **Incremento:** Página principal atractiva, calculadora funcional en vivo y catálogo con filtros.

### Sprint 2 — Carrito, Checkout simulado, Reserva de stock y PDF
- **Objetivo:** Completar el ciclo completo de simulación de pedido protegiendo el inventario y generando la Ficha PDF.
- **Sprint Backlog:** `HU-04`, `HU-05`, `HU-06`.
- **Incremento:** Carrito en sesión, checkout transaccional con cifrado Fernet y descarga PDF con ReportLab.

### Sprint 3 — Panel de alertas, Auditoría de logs y Calidad
- **Objetivo:** Blindar la operación administrativa de Alerta Roja, auditar eventos y verificar toda la calidad técnica.
- **Sprint Backlog:** `HU-07`, `HU-08`, `HU-09`.
- **Incremento:** Panel `/panel-alerta/`, excepciones propias, `logs/resceu_sistema.log`, suite `pytest`, documentación completa y preparación para Render.

---

## 5. Definition of Done (DoD), Validación y Revisión

Una historia de usuario se considera **Done** cuando:
1. Respeta la separación en 3 capas (`models`, `services`, `views/templates`) y estilo PEP 8.
2. Incluye docstrings y manejo limpio de excepciones personalizadas.
3. Dispone de pruebas automatizadas en `tests/` aprobadas con `pytest`.
4. No expone credenciales ni datos personales en el repositorio ni en logs.
5. Ha sido verificada funcionalmente en entorno local antes de preparar el despliegue.
