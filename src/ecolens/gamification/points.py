def calculate_points(category: str, confidence: float, verified_by_user: bool = False) -> dict:
    base_points = 10
    confidence_bonus = int(confidence * 10)
    verification_bonus = 5 if verified_by_user else 0
    points = base_points + confidence_bonus + verification_bonus

    badge = "Clasificador confiable" if verified_by_user and confidence >= 0.7 else None
    return {
        "points": points,
        "level_hint": f"Sigue clasificando residuos de tipo {category} para subir de nivel.",
        "badge": badge,
    }
