PRIORITY_ORDER = {"critical": 0, "high": 1, "medium": 2, "low": 3}
STATUSES = ("open", "in_progress", "resolved")
PRIORITIES = ("critical", "high", "medium", "low")


def get_work_queue(tickets):
    def sort_key(ticket):
        identifier = ticket["id"]
        number = int(identifier[1:])
        return PRIORITY_ORDER[ticket["priority"]], number

    return sorted(
        (ticket for ticket in tickets if ticket["status"] == "open"),
        key=sort_key
    )


def generate_report(tickets):
    by_status = {status: 0 for status in STATUSES}
    by_priority = {priority: 0 for priority in PRIORITIES}
    for ticket in tickets:
        by_status[ticket["status"]] += 1
        by_priority[ticket["priority"]] += 1
    return {
        "total": len(tickets),
        "by_status": by_status,
        "by_priority": by_priority,
    }
