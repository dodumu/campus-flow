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

    if (
        not isinstance(category, str)
        or category.strip().lower() not in categories
    ):
        raise ValueError("Invalid category.")

    if (
        not isinstance(urgency, str)
        or urgency.strip().lower() not in urgencies
    ):
        raise ValueError("Invalid urgency.")

    if (
        isinstance(affected_users, bool)
        or not isinstance(affected_users, int)
        or affected_users <= 0
    ):
        raise ValueError("Affected users must be a positive integer.")

    return {
        "title": title.strip(),
        "category": category.strip().title(),
        "urgency": urgency.strip().lower(),
        "affected_users": affected_users,
    }


def create_ticket(title, category, urgency, affected_users, tickets):
    validated_data = validate_ticket_data(
        title, category, urgency, affected_users
    )

    existing_ids = [
        int(ticket["id"][1:])
        for ticket in tickets
        if (
            isinstance(ticket.get("id"), str)
            and ticket["id"].startswith("T")
            and ticket["id"][1:].isdigit()
        )
    ]

    next_id = max(existing_ids, default=0) + 1
    ticket_id = f"T{next_id:03d}"

    priority = calculate_priority(
        validated_data["urgency"],
        validated_data["affected_users"],
    )

    ticket = {
        "id": ticket_id,
        "title": validated_data["title"],
        "category": validated_data["category"],
        "urgency": validated_data["urgency"],
        "affected_users": validated_data["affected_users"],
        "priority": priority,
        "status": "open",
        "assigned_to": None,
    }

    tickets.append(ticket)

    return ticket