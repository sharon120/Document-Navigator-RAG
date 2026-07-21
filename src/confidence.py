def check_confidence(results):
    if not results:
        return "LOW"

    distance = results[0]["distance"]

    if distance <= 1.2:
        return "HIGH"
    elif distance <= 1.6:
        return "MEDIUM"
    else:
        return "LOW"