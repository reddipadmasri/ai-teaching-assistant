def recommend_next_step(student_profile, topic):
    score = student_profile.get(topic, 50)
    attempts = student_profile.get(topic + "_attempts", 1)

    if score < 50:
        action = "Revision"
        difficulty = "Decrease"
    elif score > 80 and attempts <= 2:
        action = "Proceed"
        difficulty = "Increase"
    else:
        action = "Practice"
        difficulty = "Same"

    next_topic = topic

    if action == "Proceed":
        next_topic = "Advanced " + topic

    return {
        "next_topic": next_topic,
        "action": action,
        "difficulty_adjustment": difficulty
    }
