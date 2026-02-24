from app.ai_engine.feature_extraction import extract_features
from app.ai_engine.contextual_layer import apply_context
from app.ai_engine.recommendation_logic import recommend_items
from app.ai_engine.explainability import explain
from app.models.outfit_model import OutfitModel

def recommend_outfit(payload: dict):
    wardrobe = payload.get("wardrobe", [])
    context = payload.get("context", {})

    features = extract_features(wardrobe, context)
    contextual_items = apply_context(features)

    result = recommend_items(contextual_items, context)
    explanations = explain(result["explanation"])

    outfit = OutfitModel(
        items=result["items"],
        score=result["score"],
        explanation=explanations,
        occasion=context.get("occasion"),
        weather=context.get("weather")
    )

    return outfit.dict()
