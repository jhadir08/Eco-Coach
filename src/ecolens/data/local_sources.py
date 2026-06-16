def list_collection_points(district: str | None = None) -> list[dict]:
    """Placeholder for municipal APIs, open data or curated CSV files."""
    return [
        {
            "name": "Punto de acopio demo",
            "district": district or "demo",
            "materials": ["plastic", "paper", "glass"],
            "source": "manual_seed",
        }
    ]
