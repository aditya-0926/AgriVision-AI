def calculate_risk(
    temperature,
    humidity,
    confidence
):

    score = 0

    if humidity > 80:
        score += 40

    if temperature > 28:
        score += 30

    if confidence > 70:
        score += 30

    if score >= 70:
        return "High"

    elif score >= 40:
        return "Medium"

    return "Low"