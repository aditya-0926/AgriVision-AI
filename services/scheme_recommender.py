from data.govt_schemes import govt_schemes

def recommend_schemes(disease):

    recommendations = []

    if "blight" in disease.lower():
        recommendations.append(
            govt_schemes[1]
        )

    recommendations.extend(
        govt_schemes[:2]
    )

    return recommendations