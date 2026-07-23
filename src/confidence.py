def check_confidence(results):
    if not results:
        return "LOW"

    score = results[0]["distance"]

    if score >= 0.50:
        return "HIGH"
    elif score >= 0.35:
        return "MEDIUM"
    else:
        return "LOW"