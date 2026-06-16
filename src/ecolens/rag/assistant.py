def answer_recycling_question(
    question: str,
    district: str | None = None,
    user_level: str = "beginner",
) -> dict:
    """Placeholder for LLM + RAG over local recycling rules."""
    location = f" en {district}" if district else ""
    return {
        "answer": (
            f"Respuesta base para nivel {user_level}{location}. "
            "El agente RAG aun debe conectarse a la base de conocimiento local."
        ),
        "sources": ["docs/project_brief.md"],
        "needs_local_validation": True,
    }
