# Documento 4. Tablero Kanban — rescEU-Kit

El flujo de trabajo se organiza en un tablero de cuatro columnas (**Backlog**, **To Do**, **In Progress**, **Done**).

## 1. Estado del Tablero Kanban (12 Tareas)

| Backlog | To Do | In Progress | Done |
| :--- | :--- | :--- | :--- |
| *(Vacío tras completar Sprints 1–3; futuras mejoras post-entrega)* | **K-12:** Subida manual a GitHub y publicación en Render + Neon (por la alumna) | *(Sin tareas pendientes en local)* | **K-01:** Estructura modular Django en 3 capas y `.gitignore` |
| | | | **K-02:** Modelos de dominio y migración `0001_initial.py` |
| | | | **K-03:** Calculadora interactiva 72h (`RF-01`) |
| | | | **K-04:** Catálogo 4 categorías, comparador e ilustraciones SVG (`RF-02`) |
| | | | **K-05:** Carrito y checkout simulado con transacciones ACID (`RF-03`, `RNF-03`) |
| | | | **K-06:** Cifrado Fernet RGPD de datos de contacto (`RNF-04`) |
| | | | **K-07:** Panel administrativo protegido de Alerta Roja (`RF-04`) |
| | | | **K-08:** Generador PDF con ReportLab (`RF-05`) |
| | | | **K-09:** Excepciones propias, logging y 27 casos `pytest` aprobados (`UD6`, `UD7`) |
| | | | **K-10:** Extras didácticos (Test, Checklist, Centro Educativo, Perfil) y Docs |
| | | | **K-11:** Validación `flake8`, `seed_kits` idempotente y prueba HTTP en local |

## 2. Cómo replicar este tablero en GitHub Projects

Como no hay integración conectada con una cuenta externa de GitHub en esta sesión, puedes crear el tablero real en **GitHub Projects** en 2 minutos siguiendo estos pasos:

1. Entra en tu repositorio `rescEU-Kit` en GitHub y abre la pestaña **Projects** → **New project** → plantilla **Board**.
2. Crea o renombra las cuatro columnas exactas: `Backlog`, `To Do`, `In Progress`, `Done`.
3. Añade las tarjetas `K-01` a `K-12` como *Issues* o *Draft items* ubicándolas en su columna correspondiente.
