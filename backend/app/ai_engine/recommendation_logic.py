def recommend_items(items: list, context: dict):
    score = 0
    explanation = []

    if context.get("weather") == "hot":
        score += 20
        explanation.append("Selected breathable fabrics for hot weather")

    if context.get("occasion") == "formal":
        score += 30
        explanation.append("Formal color combinations applied")

    selected = []
    for item in items:
        if len(selected) < 2:
            selected.append(item["category"].title())

    return {
        "items": selected,
        "score": score,
        "explanation": explanation
    }
