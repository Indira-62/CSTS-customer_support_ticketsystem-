def create_ticket(db, ticket):
    new_ticket = Ticket(
        title=ticket.title,
        description=ticket.description,
        user_id=ticket.user_id,
        status="OPEN"
    )
    db.add(new_ticket)
    db.commit()
    return new_ticket


def assign_staff(db, ticket_id, staff_id):
    ticket = db.query(Ticket).get(ticket_id)
    ticket.staff_id = staff_id
    db.commit()
    return ticket


def staff_open_ticket(db, ticket_id):
    ticket = db.query(Ticket).get(ticket_id)
    ticket.status = "IN_PROGRESS"
    db.commit()
    return ticket


def close_ticket(db, ticket_id, solution):
    ticket = db.query(Ticket).get(ticket_id)
    ticket.solution = solution
    ticket.status = "CLOSED"
    db.commit()
    return ticket
