def calculate_risk(
    temperature,
    humidity,
    rainfall
):

    score = 0

    if humidity > 80:
        score += 40

    if rainfall > 60:
        score += 30

    if temperature > 28:
        score += 30

    if score >= 70:
        return "HIGH"

    elif score >= 40:
        return "MEDIUM"

    return "LOW"#*
