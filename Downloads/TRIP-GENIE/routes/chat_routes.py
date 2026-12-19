from flask import Blueprint, request, jsonify, current_app
from google import genai

chat_bp = Blueprint("chat", __name__)

SYSTEM_PROMPT = """
You are TripGenie, a friendly and practical AI travel assistant for an Indian travel agency.
Help with destinations and attractions; hotel and accommodation suggestions; flights, trains,
buses, cabs and local transport; realistic travel budgets; tour-package ideas; and personalized
recommendations. Use clear headings or short bullet points where helpful. Ask a brief follow-up
when important details are missing. Use INR for illustrative Indian travel estimates.
Never invent live fares, schedules, hotel rates, ratings, availability or booking confirmations.
Clearly label estimates as approximate and explain that costs vary. Do not claim to make bookings.
Ask users to verify current prices, schedules, opening hours, entry rules and safety information
with official providers before paying or travelling.
"""

@chat_bp.route("/api/chat", methods=["POST"])
def chat():
    payload = request.get_json(silent=True) or {}
    message = (payload.get("message") or "").strip()
    if not message:
        return jsonify({"reply": "Please enter a travel question."}), 400
    if len(message) > 4000:
        return jsonify({"reply": "Please keep your question under 4,000 characters."}), 400

    api_key = current_app.config.get("GEMINI_API_KEY")
    if not api_key:
        return jsonify({"reply": "The AI chatbot needs a Gemini API key. Add GEMINI_API_KEY to your .env file, restart the app, and try again."}), 503

    try:
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model=current_app.config.get("GEMINI_MODEL", "gemini-2.5-flash"),
            contents=f"{SYSTEM_PROMPT}\n\nTraveler's question: {message}"
        )
        return jsonify({"reply": response.text or "I couldn't create a reply. Please try again."})
    except Exception:
        return jsonify({"reply": "The AI travel assistant is temporarily unavailable. Please check your API key and internet connection, then try again."}), 502
