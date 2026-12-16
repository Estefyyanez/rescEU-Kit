# Día 1 — Evidencias de Trabajo y Estado del Repositorio Git

## 1. Entregables del Día 1 cubiertos

1. **Justificación de Scrum:** [01_justificacion_scrum.md](./01_justificacion_scrum.md).
2. **Estructura inicial de carpetas:** `config/`, `app/models/`, `app/services/`, `app/views/`, `app/templates/`, `app/static/`, `tests/`, `docs/`, `logs/`.
3. **Archivo `.gitignore`:** Configurado en la raíz para excluir `.venv/`, `db.sqlite3`, `.env`, `__pycache__/`, `staticfiles/` y `logs/*.log`.
4. **Product Backlog inicial:** [02_product_backlog_inicial.md](./02_product_backlog_inicial.md).
5. **Tablero Kanban inicial:** [03_tablero_kanban_inicial.md](./03_tablero_kanban_inicial.md).

## 2. Estado real de Git en el equipo local

Durante la comprobación inicial del entorno en Windows (`git --version` y búsqueda en rutas estándar), **Git no se encuentra instalado actualmente en este ordenador**.

Por transparencia académica, **no se han simulado commits ni ramas inexistentes**. En su lugar:

- El proyecto queda preparado con su `.gitignore` y estructura limpia para iniciar el repositorio en cuanto se instale Git (por ejemplo, con Git for Windows o GitHub Desktop) o para subir directamente la carpeta completa a GitHub mediante su interfaz web.
- Convención de ramas planificada para el flujo de trabajo:
  - `main`: versión estable lista para demostración y despliegue en Render.
  - `develop`: rama de integración continua entre Sprints.
  - `feature/<nombre>`: ramas temporales para cada historia (`feature/calculadora-72h`, `feature/checkout-acid`, `feature/alerta-roja`).

### Comandos exactos para inicializar Git cuando esté instalado

```bash
git init -b main
git add .
git commit -m "chore: estructura inicial proyecto rescEU-Kit (Dia 1)"
git checkout -b develop
```

---

## 3. Actualización del estado de publicación (16/12/2026)

Aunque en el equipo local no se instaló el cliente `git` de consola, el proyecto fue publicado correctamente en GitHub mediante subida directa y flujo de *Pull Request*, quedando operativo junto con su tablero y despliegue:

- **Repositorio GitHub (`main`):** https://github.com/Estefyyanez/rescEU-Kit *(último commit verificado en `main`: `ed8f9dd`, Merge pull request #1 `mejora-visual-pdf`)*.
- **Tablero Kanban (GitHub Projects):** https://github.com/users/Estefyyanez/projects/3.
- **Aplicación publicada (Render + Neon PostgreSQL):** https://resceu-kit.onrender.com.
