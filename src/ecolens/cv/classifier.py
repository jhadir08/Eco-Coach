WASTE_CATEGORIES = ["plastic", "paper", "organic", "glass", "metal", "electronic"]


def classify_image_bytes(image_bytes: bytes, filename: str | None = None) -> dict:
    """Placeholder for the YOLOv8 + EfficientNet pipeline."""
    if not image_bytes:
        return {
            "category": "unknown",
            "confidence": 0.0,
            "needs_review": True,
            "message": "No se recibio una imagen valida.",
            "alternatives": WASTE_CATEGORIES,
        }

    return {
        "category": "unknown",
        "confidence": 0.0,
        "needs_review": True,
        "message": (
            "Pipeline CV pendiente. Conectar aqui YOLOv8-nano, preprocesamiento CLAHE "
            "y verificacion de incertidumbre."
        ),
        "alternatives": WASTE_CATEGORIES[:3],
    }
