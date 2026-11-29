def calculate_priority(
    urgency,
    people_affected=0,
    infrastructure_damage=False,
    confidence=0.5
):

    # Urgency score
    urgency_score = {
        "Critical": 40,
        "High": 30,
        "Medium": 20,
        "Low": 10
    }

    score = urgency_score.get(urgency, 5)

    # Add score for people affected
    score += min(people_affected * 5, 25)

    # Add score for infrastructure damage
    if infrastructure_damage:
        score += 15

    # Add small confidence contribution
    score += int(confidence * 5)

    # Maximum score = 100
    score = min(score, 100)

    # Convert score into priority level
    if score >= 90:
        level = "Critical"

    elif score >= 70:
        level = "High"

    elif score >= 40:
        level = "Medium"

    else:
        level = "Low"

    return score, level