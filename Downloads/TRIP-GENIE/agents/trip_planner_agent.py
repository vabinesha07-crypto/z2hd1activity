from services.gemini_service import generate_trip_plan

def run_trip_planner(trip_details, weather):
    """Coordinate trip planning and return a structured travel plan."""
    return generate_trip_plan(trip_details, weather)
