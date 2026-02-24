def extract_features(wardrobe_items: list, context: dict):
    features = []

    for item in wardrobe_items:
        features.append({
            "category": item.get("category"),
            "color": item.get("color"),
            "season": item.get("season"),
            "occasion": item.get("occasion")
        })

    return {
        "items": features,
        "context": context
    }
