def ai_decide_priority(description):
    desc = description.lower()

    high_keywords = ["fire", "leak", "short circuit", "danger", "gas", "shock", "burst", "smoke", "burn"]
    medium_keywords = ["not working", "broken", "slow", "noise", "crack", "overheat"]
    low_keywords = ["dirty", "dust", "paint", "clean", "light", "fan"]

    high_matches = []
    medium_matches = []
    low_matches = []

    for word in high_keywords:
        if word in desc:
            high_matches.append(word)

    for word in medium_keywords:
        if word in desc:
            medium_matches.append(word)

    for word in low_keywords:
        if word in desc:
            low_matches.append(word)

    if high_matches:
        priority = "High"
    elif medium_matches:
        priority = "Medium"
    else:
        priority = "Low"

    return priority, high_matches, medium_matches, low_matches


if __name__ == "__main__":
    priority, high, medium, low = ai_decide_priority(
        "There is smoke and the fan is not working"
    )

    print("Priority:", priority)
    print("High keywords:", high)
    print("Medium keywords:", medium)
    print("Low keywords:", low)
