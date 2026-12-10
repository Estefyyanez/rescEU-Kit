# Día 1 — Justificación de la Metodología Scrum en rescEU-Kit

> **Evaluación:** UF2406 (E2) — Certificado IFCD0210  
> **Proyecto:** rescEU-Kit (*Prepárate para las próximas 72 horas*)

## 1. ¿Por qué Scrum es adecuado para rescEU-Kit?

En **rescEU-Kit** desarrollamos una plataforma educativa de preparación familiar para 72 horas con calculadora, catálogo de kits, carrito con control transaccional de stock, panel de Alerta Roja simulada y generación de ficha en PDF.

Aplicar **Scrum** frente al modelo tradicional en **Cascada (Waterfall)** aporta cuatro ventajas claras para este proyecto y para un entorno de aprendizaje principiante:

1. **Entrega temprana de valor (MVP desde el Sprint 1):** En lugar de esperar al final del proyecto para tener algo usable, el Sprint 1 ya entrega la página principal, la calculadora de 72 horas y el catálogo segmentado funcionando en Django.
2. **Adaptabilidad ante cambios y prioridades:** Si surge un ajuste en una regla (por ejemplo, aclarar que las raciones usan un factor uniforme de 3 L y 2.000 kcal por persona) o se añade una mejora extra (como el test de preparación o el comparador), el *Product Backlog* permite incorporarlo sin rehacer documentos cerrados.
3. **Reducción de riesgos técnicos paso a paso:** Se validan primero los modelos y cálculos, después las transacciones ACID y el bloqueo de stock, y finalmente el panel de alertas, el cifrado RGPD y las pruebas automatizadas.
4. **Claridad para trabajar con *Vibe Coding*:** Dividir el trabajo en historias cortas y Sprints facilita revisar cada incremento, entender el código generado y comprobar que las pruebas pasan antes de seguir avanzando.

## 2. Comparativa Scrum vs. Cascada

| Criterio | Modelo en Cascada | Scrum (Aplicado en rescEU-Kit) |
| :--- | :--- | :--- |
| **Primera versión funcional** | Al final de todas las fases. | Al cierre del Sprint 1 (MVP). |
| **Detección de errores** | Tardía (fase final de pruebas). | Continua en cada Sprint con `pytest`. |
| **Flexibilidad** | Baja ante cambios de requisitos. | Alta mediante priorización del backlog. |
| **Seguimiento** | Documentos estáticos por fase. | Tablero Kanban y revisiones de Sprint. |
