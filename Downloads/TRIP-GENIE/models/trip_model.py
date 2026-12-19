def validate_trip_form(form):
    destination = (form.get("destination") or "").strip()
    if not destination:
        raise ValueError("Please enter a destination.")

    try:
        days = int(form.get("days", "1"))
        travellers = int(form.get("travellers", "1"))
        budget = float(form.get("budget", "0"))
    except (TypeError, ValueError):
        raise ValueError("Days, travellers and budget must be valid numbers.")

    if not 1 <= days <= 14:
        raise ValueError("Trip duration must be between 1 and 14 days.")
    if not 1 <= travellers <= 20:
        raise ValueError("Travellers must be between 1 and 20.")
    if budget <= 0:
        raise ValueError("Please enter a budget greater than zero.")

    interests = form.getlist("interests")
    allowed = {"Nature", "Adventure", "History", "Food", "Shopping", "Culture", "Beaches", "Photography"}
    interests = [item for item in interests if item in allowed]

    return {
        "source": (form.get("source") or "").strip(),
        "destination": destination,
        "start_date": form.get("start_date", ""),
        "end_date": form.get("end_date", ""),
        "days": days,
        "travellers": travellers,
        "budget": budget,
        "currency": form.get("currency", "INR"),
        "interests": interests,
        "travel_style": form.get("travel_style", "Balanced")
    }
