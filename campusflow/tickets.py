def calculate_priority(urgency, affected_users):
    if urgency == "high" and affected_users >= 10:
        return "critical"
    elif urgency == "high" or affected_users >= 10:
        return "high"
    elif urgency == "medium" or affected_users >= 3:
        return "medium"
    else:
        return "low"

def validate_ticket_data(title, category, urgency, affected_users):
    categories = ["network", "hardware", "software", "other"]
    urgencies = ["low", "medium", "high"]

    if not isinstance(title, str) or not title.strip():
        raise ValueError("Ticket title cannot be empty.")

    if not isinstance(category, str) or category.strip().lower() not in categories:
        raise ValueError("Invalid category.")

    if not isinstance(urgency, str) or urgency.strip().lower() not in urgencies:
        raise ValueError("Invalid urgency.")

    if isinstance(affected_users, bool) or not isinstance(affected_users, int) or affected_users <= 0:
        raise ValueError("Affected users must be a positive integer.")

    return {
        "title": title.strip(),
        "category": category.strip().title(),
        "urgency": urgency.strip().lower(),
        "affected_users": affected_users,
    }        