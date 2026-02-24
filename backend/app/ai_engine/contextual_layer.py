def apply_context(features: dict):
    context = features.get("context", {})
    filtered_items = []

    for item in features["items"]:
        if context.get("weather") == "hot" and item.get("season") == "winter":
            continue
        filtered_items.append(item)

    return filtered_items
