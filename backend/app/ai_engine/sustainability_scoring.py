def calculate_cost_per_wear(cost: float, wears: int) -> float:
    if wears <= 0:
        return cost
    return round(cost / wears, 2)

def calculate_eco_score(cost_per_wear: float) -> float:
    """
    Lower cost-per-wear → higher sustainability
    Scale: 0–100
    """
    if cost_per_wear <= 1:
        return 95.0
    elif cost_per_wear <= 5:
        return 80.0
    elif cost_per_wear <= 10:
        return 60.0
    else:
        return 40.0
