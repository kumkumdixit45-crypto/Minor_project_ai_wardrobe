def generate_stylist_reply(message: str, context: dict | None = None):
    """
    Simple rule-based conversational stylist.
    LLM (OpenAI / Gemini / Azure) can be plugged in later.
    """

    message = message.lower()

    if "formal" in message:
        return "For a formal look, try neutral colors with structured pieces."

    if "hot" in message or "summer" in message:
        return "Light fabrics like cotton or linen work best in hot weather."

    if "sustainable" in message:
        return "Choose outfits you already own to reduce fashion waste."

    return "Tell me the occasion, weather, or style you prefer 😊"
