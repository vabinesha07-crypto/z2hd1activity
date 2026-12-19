import json
from google import genai
from google.genai import types
from flask import current_app

def _fallback_plan(details, weather):
    destination = details["destination"]
    days = details["days"]
    interests = details["interests"] or ["sightseeing"]
    budget = details["budget"]
    itinerary = []
    for day in range(1, days + 1):
        interest = interests[(day - 1) % len(interests)]
        itinerary.append({
            "day": day,
            "title": f"Explore {destination} - Day {day}",
            "morning": f"Visit a well-known {interest} attraction in {destination}. Check local opening hours before travelling.",
            "afternoon": f"Explore a nearby neighbourhood and enjoy local food.",
            "evening": "Enjoy a relaxed evening and return to your accommodation.",
            "estimated_cost": round(budget / max(days, 1) * 0.7, 2)
        })
    return {
        "trip_title": f"{days}-day trip to {destination}",
        "overview": f"A suggested {days}-day itinerary for {destination}, based on your selected interests.",
        "best_time_note": "Check seasonal conditions and attraction opening hours before departure.",
        "itinerary": itinerary,
        "packing_tips": ["Carry valid identification and booking details.", "Check the local weather before leaving.", "Keep some flexibility in your schedule."],
        "local_tips": ["Confirm current prices and opening hours directly with providers.", "Use reputable transport services.", "Respect local customs and site rules."],
        "budget_breakdown": {
            "transport": round(budget * 0.25, 2),
            "accommodation": round(budget * 0.35, 2),
            "food": round(budget * 0.20, 2),
            "activities": round(budget * 0.15, 2),
            "miscellaneous": round(budget * 0.05, 2)
        },
        "disclaimer": "Fallback sample plan: Gemini was not available. Verify all places, prices, schedules and travel details independently."
    }

def generate_trip_plan(details, weather):
    api_key = current_app.config.get("GEMINI_API_KEY")
    if not api_key:
        plan = _fallback_plan(details, weather)
        plan["mode"] = "sample"
        return plan

    prompt = f"""
You are TripGenie, a careful travel-planning assistant. Create a practical suggested trip plan.
Use the supplied user preferences. Do not claim to book anything. Do not invent exact live prices,
opening hours, transport schedules, or guaranteed availability. If uncertain, say the user must verify.
Return ONLY valid JSON with this exact shape:
{{
 "trip_title": "short title",
 "overview": "2-3 sentence overview",
 "best_time_note": "seasonal/general note",
 "itinerary": [
  {{"day": 1, "title": "day title", "morning": "activity", "afternoon": "activity",
    "evening": "activity", "estimated_cost": 0}}
 ],
 "packing_tips": ["tip"],
 "local_tips": ["tip"],
 "budget_breakdown": {{"transport": 0, "accommodation": 0, "food": 0, "activities": 0, "miscellaneous": 0}},
 "disclaimer": "short verification disclaimer"
}}
Requirements:
- Generate exactly {details['days']} itinerary day(s).
- Keep the total estimated budget allocation close to {details['budget']} {details['currency']}.
- Make activities fit the destination and interests, but do not fabricate certainty.
- Use a sensible pace and avoid suggesting unsafe or illegal activities.
- User source city: {details['source'] or 'Not specified'}.
- Destination: {details['destination']}.
- Dates: {details['start_date']} to {details['end_date']}.
- Travellers: {details['travellers']}.
- Budget: {details['budget']} {details['currency']}.
- Interests: {', '.join(details['interests']) or 'General sightseeing'}.
- Travel style: {details['travel_style']}.
- Weather information (may be unavailable): {json.dumps(weather, ensure_ascii=False)}.
"""
    try:
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model=current_app.config.get("GEMINI_MODEL", "gemini-2.5-flash"),
            contents=prompt,
            config=types.GenerateContentConfig(response_mime_type="application/json")
        )
        data = json.loads(response.text)
        if not isinstance(data, dict) or not isinstance(data.get("itinerary"), list):
            raise ValueError("Gemini returned an unexpected response format.")
        data["mode"] = "gemini"
        data.setdefault("disclaimer", "AI-generated suggestions can be inaccurate. Verify details before travelling.")
        return data
    except Exception as exc:
        plan = _fallback_plan(details, weather)
        plan["mode"] = "sample"
        plan["disclaimer"] = f"Gemini request could not be completed ({type(exc).__name__}). Showing a sample plan instead. Verify all travel details."
        return plan
