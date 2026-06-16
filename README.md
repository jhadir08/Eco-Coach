# Eco Coach / EcoLens

EcoLens es una plataforma de reciclaje inteligente que combina vision por
computadora, agente conversacional, gamificacion e inteligencia comunitaria
predictiva para mejorar la clasificacion de residuos domesticos.

Este repositorio contiene la estructura inicial del MVP descrito en el
documento tecnico.

## Modulos principales

- `backend/`: API con FastAPI para clasificacion, chat, impacto y gamificacion.
- `frontend/`: MVP con Streamlit para demo rapida.
- `src/ecolens/`: logica reutilizable de vision, RAG, prediccion, impacto y datos.
- `data/`: datos crudos, procesados y base de conocimiento local.
- `models/`: pesos de modelos y artefactos entrenados.
- `docs/`: arquitectura, roadmap y reparto de trabajo.

## Requisitos base

- Python 3.11 o superior.
- PostgreSQL para persistencia local.
- Docker Desktop opcional para levantar servicios auxiliares.

## Primer setup local

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[dev]"
Copy-Item .env.example .env
```

## Ejecutar API

```powershell
$env:PYTHONPATH = "src"
uvicorn backend.app.main:app --reload
```

API local:

- Health check: `http://127.0.0.1:8000/health`
- Docs: `http://127.0.0.1:8000/docs`

## Ejecutar frontend MVP

En otra terminal:

```powershell
$env:PYTHONPATH = "src"
streamlit run frontend/streamlit_app.py
```

## Trabajo en equipo

- Usar `main` como rama estable.
- Crear ramas por tarea: `feature/cv-api`, `feature/rag-agent`, etc.
- Abrir pull requests para revisar cambios entre integrantes.
- Mantener commits pequenos y descriptivos.
- No subir archivos `.env`, datasets pesados ni pesos de modelos sin acuerdo.
