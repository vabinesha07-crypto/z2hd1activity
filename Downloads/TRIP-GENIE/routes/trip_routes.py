from flask import Blueprint, render_template, request
from agents.trip_planner_agent import run_trip_planner
from models.trip_model import validate_trip_form
from services.weather_service import get_weather
from services.geocoding_service import geocode_place
from database.db import save_trip, recent_trips

trip_bp = Blueprint("trips", __name__)

@trip_bp.route("/plan", methods=["POST"])
def plan_trip():
    try:
        details = validate_trip_form(request.form)
    except ValueError as error:
        return render_template("index.html", error=str(error), recent=recent_trips()), 400

    weather = get_weather(details["destination"])
    plan = run_trip_planner(details, weather)
    location = geocode_place(details["destination"])
    trip_id = save_trip(details)

    return render_template(
        "result.html",
        details=details,
        weather=weather,
        plan=plan,
        location=location,
        trip_id=trip_id
    )
