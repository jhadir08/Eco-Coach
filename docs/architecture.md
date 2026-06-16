# Architecture

## Capas

1. Interfaz de usuario: Streamlit para MVP y futura PWA React.
2. API: FastAPI con endpoints versionados.
3. Agentes y modelos: vision, RAG, personalizacion, gamificacion e impacto.
4. Datos: PostgreSQL, vector store y datasets locales.
5. Analitica comunitaria: prediccion de volumen, IIAC y dashboards.

## Flujo de clasificacion

1. Usuario sube una foto.
2. API recibe la imagen en `/api/v1/classify`.
3. Modulo CV aplica preprocesamiento, deteccion y clasificacion.
4. Si la confianza es alta, se registra la categoria.
5. Si la confianza es media o baja, se solicita verificacion o apoyo del agente.
6. La correccion del usuario alimenta el dataset de mejora continua.

## Flujo del agente RAG

1. Usuario pregunta por clasificacion o normas locales.
2. API recibe la consulta en `/api/v1/chat`.
3. Se buscan fragmentos relevantes en la base de conocimiento.
4. El LLM responde con contexto local y explicacion educativa.
5. La respuesta marca si necesita validacion municipal.

## Flujo de impacto

1. Accion de reciclaje clasificada.
2. Se calcula CO2 evitado por categoria.
3. Se agregan puntos de gamificacion.
4. Se actualiza el IIAC comunitario.
5. Los datos agregados alimentan predicciones por zona.
