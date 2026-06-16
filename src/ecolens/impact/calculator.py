CO2_FACTORS_BY_CATEGORY = {
    "plastic": 1.5,
    "paper": 1.1,
    "glass": 0.3,
    "metal": 4.0,
    "organic": 0.6,
    "electronic": 6.0,
}

KG_CO2_PER_TREE_YEAR = 21.0


def calculate_environmental_impact(
    category: str,
    kilograms: float,
    community_participation_rate: float,
) -> dict:
    factor = CO2_FACTORS_BY_CATEGORY.get(category, 1.0)
    co2_avoided = kilograms * factor
    trees_equivalent = co2_avoided / KG_CO2_PER_TREE_YEAR
    iiac = co2_avoided * community_participation_rate

    return {
        "co2_kg_avoided": round(co2_avoided, 3),
        "trees_equivalent": round(trees_equivalent, 3),
        "iiac": round(iiac, 3),
        "explanation": (
            "Estimacion inicial. Ajustar factores con fuentes locales antes del piloto."
        ),
    }
