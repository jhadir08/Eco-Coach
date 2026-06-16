def predict_weekly_recycling_volume(history_rows: list[dict]) -> dict:
    """Placeholder for Prophet or scikit-learn forecasting."""
    if not history_rows:
        return {"predicted_kg": 0.0, "confidence": "low", "method": "empty_baseline"}

    total_kg = sum(float(row.get("kilograms", 0)) for row in history_rows)
    average_kg = total_kg / len(history_rows)
    return {
        "predicted_kg": round(average_kg * 7, 2),
        "confidence": "baseline",
        "method": "moving_average_placeholder",
    }
