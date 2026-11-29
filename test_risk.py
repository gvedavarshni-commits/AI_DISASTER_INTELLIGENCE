from risk_engine import calculate_priority


score, level = calculate_priority(
    urgency="Critical",
    people_affected=10,
    infrastructure_damage=True,
    confidence=0.9
)


print("Priority Score:", score)
print("Priority Level:", level)