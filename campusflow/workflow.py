def find_ticket(tickets, ticket_id):
    for ticket in tickets:
        if ticket["id"] == ticket_id:
            return ticket
    raise ValueError(f"Ticket {ticket_id} not found")


def assign_ticket(tickets, ticket_id, staff_name):
    if not isinstance(staff_name, str) or not staff_name.strip():
        raise ValueError("Staff name cannot be empty")
    ticket = find_ticket(tickets, ticket_id)
    if ticket["status"] == "resolved":
        raise ValueError("Reopen the ticket before assigning staff")
    ticket["assigned_to"] = staff_name.strip()
    return ticket


def update_status(tickets, ticket_id, new_status):
    ticket = find_ticket(tickets, ticket_id)
    if not isinstance(new_status, str):
        raise ValueError("Invalid status")
    status = new_status.strip().lower()
    allowed = {"open": "in_progress", "in_progress": "resolved"}
    if ticket["status"] not in allowed or allowed[ticket["status"]] != status:
        raise ValueError("Invalid status transition; use reopen_ticket for resolved tickets")
    if status == "in_progress" and not ticket.get("assigned_to"):
        raise ValueError("Assign the ticket before starting work")
    ticket["status"] = status
    return ticket


def reopen_ticket(tickets, ticket_id):
    ticket = find_ticket(tickets, ticket_id)
    if ticket["status"] != "resolved":
        raise ValueError("Only resolved tickets can be reopened")
    ticket["status"] = "open"
    return ticket
