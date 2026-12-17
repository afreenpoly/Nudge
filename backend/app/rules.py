from datetime import timedelta

DEFAULTS = {
    "nudge": 7,
    "second_nudge": 14,
    "ghost_check": 21,
    "thank_you": 1,
    "check_in": 5,
    "offer_deadline": 2,
    "stale": 21,
}
KINDS = {
    "Applied": ["nudge", "second_nudge", "ghost_check"],
    "Screening": ["thank_you", "check_in"],
    "Interview": ["thank_you", "check_in"],
    "Offer": ["offer_deadline"],
}


def schedule(status, anchor, days):
    for kind in KINDS.get(status, []):
        due = anchor
        left = days[kind]
        while left:
            due += timedelta(days=1)
            if kind != "check_in" or due.weekday() < 5:
                left -= 1
        yield kind, due


def bucket(due, clock):
    delta = (due - clock).days
    if delta < 0:
        return "overdue"
    if delta == 0:
        return "today"
    if delta <= 7:
        return "upcoming"
    return None


def draft(app, kind):
    if kind == "ghost_check":
        return "Review this application before marking it Ghosted."
    if kind == "offer_deadline":
        return "Check the offer deadline and next steps."
    if kind == "thank_you":
        return f"Thank you for your time discussing the {app.role} role at {app.company}. I appreciated learning about the team."
    return f"Hello, I’m following up on the {app.role} role at {app.company}. I’m still interested and would appreciate any update on next steps. Thank you!"
