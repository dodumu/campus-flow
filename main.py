import json
from pathlib import Path

from campusflow.workflow import assign_ticket, update_status, reopen_ticket
from campusflow.reports import get_work_queue, generate_report


DATA_FILE = Path("data/tickets.json")
CATEGORIES = {"network": "Network", "hardware": "Hardware", "software": "Software", "other": "Other"}
URGENCIES = {"low", "medium", "high"}


def calculate_priority(urgency, affected_users):
    if urgency == "high" and affected_users >= 10:
        return "critical"
    if urgency == "high" or affected_users >= 10:
        return "high"
    if urgency == "medium" or affected_users >= 3:
        return "medium"
    return "low"


def load_tickets():
    if not DATA_FILE.exists():
        return []
    try:
        with DATA_FILE.open("r", encoding="utf-8") as handle:
            tickets = json.load(handle)
    except (json.JSONDecodeError, UnicodeError) as error:
        raise ValueError(f"Cannot load ticket data: {error}") from error
    if not isinstance(tickets, list) or not all(isinstance(item, dict) for item in tickets):
        raise ValueError("Ticket data must be a list of ticket objects")
    required = {"id", "title", "category", "urgency", "affected_users", "priority", "status", "assigned_to"}
    ids = []
    for ticket in tickets:
        if not required.issubset(ticket):
            raise ValueError("Stored ticket is missing required fields")
        identifier = ticket["id"]
        if not isinstance(identifier, str) or not identifier.startswith("T") or not identifier[1:].isdigit():
            raise ValueError("Stored ticket has an invalid ID")
        ids.append(identifier)
    if len(ids) != len(set(ids)):
        raise ValueError("Stored tickets contain duplicate IDs")
    return tickets


def save_tickets(tickets):
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    temporary = DATA_FILE.with_name(DATA_FILE.name + ".tmp")
    try:
        with temporary.open("w", encoding="utf-8") as handle:
            json.dump(tickets, handle, indent=2)
        temporary.replace(DATA_FILE)
    finally:
        temporary.unlink(missing_ok=True)


def create_ticket(tickets, title, category, urgency, affected_users):
    if not isinstance(title, str) or not title.strip():
        raise ValueError("Title cannot be blank")
    if not isinstance(category, str) or category.strip().lower() not in CATEGORIES:
        raise ValueError("Category must be Network, Hardware, Software or Other")
    if not isinstance(urgency, str) or urgency.strip().lower() not in URGENCIES:
        raise ValueError("Urgency must be low, medium or high")
    if type(affected_users) is not int or affected_users <= 0:
        raise ValueError("Affected users must be a positive integer")
    category = CATEGORIES[category.strip().lower()]
    urgency = urgency.strip().lower()
    next_number = max((int(item["id"][1:]) for item in tickets), default=0) + 1
    ticket = {
        "id": f"T{next_number:03d}",
        "title": title.strip(),
        "category": category,
        "urgency": urgency,
        "affected_users": affected_users,
        "priority": calculate_priority(urgency, affected_users),
        "status": "open",
        "assigned_to": None,
    }
    tickets.append(ticket)
    return ticket


def display_ticket(ticket):
    for key, value in ticket.items():
        print(f"{key}: {value}")


def choose_ticket(tickets):
    ticket_id = input("Ticket ID: ").strip().upper()
    for ticket in tickets:
        if ticket["id"] == ticket_id:
            return ticket
    raise ValueError(f"Ticket {ticket_id} not found")


def run():
    try:
        tickets = load_tickets()
    except (ValueError, OSError) as error:
        print(f"Startup error: {error}")
        return

    options = """
CampusFlow
1. Create ticket
2. List tickets
3. View ticket
4. Assign ticket
5. Update status
6. Reopen ticket
7. Work queue
8. Reports
9. Exit
"""
    while True:
        print(options)
        choice = input("Choose an option: ").strip()
        try:
            changed = False
            if choice == "1":
                title = input("Title: ")
                category = input("Category (Network/Hardware/Software/Other): ")
                urgency = input("Urgency (low/medium/high): ")
                affected_text = input("Affected users: ").strip()
                if not affected_text.isdecimal():
                    raise ValueError("Affected users must be a positive integer")
                ticket = create_ticket(tickets, title, category, urgency, int(affected_text))
                display_ticket(ticket)
                changed = True
            elif choice == "2":
                if not tickets:
                    print("No tickets found")
                for ticket in tickets:
                    print(f'{ticket["id"]}: {ticket["title"]} | {ticket["priority"]} | {ticket["status"]}')
            elif choice == "3":
                display_ticket(choose_ticket(tickets))
            elif choice == "4":
                ticket_id = input("Ticket ID: ").strip().upper()
                name = input("Staff name: ")
                display_ticket(assign_ticket(tickets, ticket_id, name))
                changed = True
            elif choice == "5":
                ticket_id = input("Ticket ID: ").strip().upper()
                status = input("New status (in_progress/resolved): ")
                display_ticket(update_status(tickets, ticket_id, status))
                changed = True
            elif choice == "6":
                ticket_id = input("Ticket ID: ").strip().upper()
                display_ticket(reopen_ticket(tickets, ticket_id))
                changed = True
            elif choice == "7":
                queue = get_work_queue(tickets)
                if not queue:
                    print("No open tickets")
                for ticket in queue:
                    print(f'{ticket["id"]}: {ticket["title"]} | {ticket["priority"]}')
            elif choice == "8":
                report = generate_report(tickets)
                print(f'Total tickets: {report["total"]}')
                print("By status:")
                for status, count in report["by_status"].items():
                    print(f"  {status}: {count}")
                print("By priority:")
                for priority, count in report["by_priority"].items():
                    print(f"  {priority}: {count}")
            elif choice == "9":
                print("Goodbye")
                return
            else:
                print("Invalid menu option")
            if changed:
                save_tickets(tickets)
        except (ValueError, OSError) as error:
            print(f"Error: {error}")
        except (EOFError, KeyboardInterrupt):
            print("\\nGoodbye")
            return


if __name__ == "__main__":
    run()
