# Team Workflow

## Roles sugeridos para 4 integrantes

1. CV + API de clasificacion.
   - YOLOv8, preprocesamiento, endpoint `/classify` y manejo de incertidumbre.
2. RAG + datos locales.
   - Base de conocimiento, agente conversacional, puntos de acopio y normas.
3. Data engineering + prediccion.
   - PostgreSQL, pipeline de eventos, clustering y prediccion de volumen.
4. Frontend + UX + gamificacion.
   - Streamlit MVP, dashboard de impacto, leaderboard y modos inclusivos.

## Flujo de ramas

- `main`: version estable.
- `feature/cv-api`: clasificacion e inferencia.
- `feature/rag-agent`: agente conversacional.
- `feature/data-pipeline`: base de datos y predicciones.
- `feature/frontend-mvp`: Streamlit y dashboards.

## Reglas de colaboracion

- Cada integrante trabaja en su rama.
- Todo cambio entra por pull request.
- Antes de abrir PR, ejecutar `pytest`.
- Los datasets grandes y modelos entrenados no se suben al repo sin acuerdo.
- Documentar variables nuevas en `.env.example`.
