# TripGenie AI – Smart Travel Planning Agent

TripGenie is a Flask mini-project that creates personalized, AI-assisted travel plans using Gemini. It includes a trip form, day-wise itinerary, budget allocation, a weather snapshot, a destination map, SQLite trip history, and a travel Q&A chat.

## Features
- Collects source city, destination, dates, trip duration, travellers, budget, interests and travel style.
- Uses Gemini to create a structured itinerary and travel tips.
- Uses Open-Meteo for destination geocoding and a short weather snapshot.
- Displays an approximate destination map with Leaflet and OpenStreetMap.
- Saves submitted trip details in SQLite.
- Includes a Gemini-powered travel Q&A endpoint.
- Provides a sample-plan fallback if the Gemini key is not configured or the API is unavailable.

## Requirements
- Python 3.10 or newer
- Internet connection for Gemini, weather, map tiles and external fonts
- A Gemini API key for AI-generated plans and chat

## Run in VS Code (Windows PowerShell)

1. Extract the ZIP file.
2. Open the `TripGenie-AI` folder in VS Code.
3. Open Terminal → New Terminal.
4. Create a virtual environment:

   ```powershell
   python -m venv venv
   ```

5. Activate it:

   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, run this once in that terminal:

   ```powershell
   Set-ExecutionPolicy -Scope Process RemoteSigned
   ```

   Then activate the environment again.

6. Install packages:

   ```powershell
   pip install -r requirements.txt
   ```

7. Create your local environment file:

   ```powershell
   Copy-Item .env.example .env
   ```

8. Open `.env` and replace `YOUR_GEMINI_API_KEY_HERE` with your own Gemini API key. Keep the key private and do not upload `.env` to GitHub.

9. Start the app:

   ```powershell
   python app.py
   ```

10. Open this address in your browser:

    http://127.0.0.1:5000

## Gemini API key
Get an API key through Google AI Studio: https://aistudio.google.com/app/apikey

If you do not add a key, the application still runs in sample mode. The itinerary is then a demonstration template, not an AI-generated destination research result.

## Project structure

```text
TripGenie-AI/
├── app.py
├── config.py
├── .env.example
├── .gitignore
├── requirements.txt
├── README.md
├── agents/
│   ├── __init__.py
│   └── trip_planner_agent.py
├── services/
│   ├── __init__.py
│   ├── gemini_service.py
│   ├── weather_service.py
│   └── geocoding_service.py
├── models/
│   ├── __init__.py
│   └── trip_model.py
├── database/
│   ├── __init__.py
│   └── db.py
├── routes/
│   ├── __init__.py
│   ├── trip_routes.py
│   └── chat_routes.py
├── templates/
│   ├── index.html
│   └── result.html
├── static/
│   ├── css/style.css
│   └── js/
│       ├── script.js
│       ├── map.js
│       └── chat.js
└── instance/
    └── tripgenie.db  (created automatically)
```

## Important notes
- The application suggests plans; it does not book flights, hotels or activities.
- Weather shown is a current/short-range snapshot, not a long-range guarantee for the trip dates.
- AI-generated places, costs, opening hours and travel information can be inaccurate. Verify details with official providers before making decisions.
- The map pin indicates an approximate destination location, not a route.
- This is a mini-project prototype. Add authentication, stronger validation, rate limiting and production deployment configuration before public deployment.


## AI Chatbot and Travel Agency features

- **AI Travel Chatbot:** Ask about destinations, attractions, accommodation, flights, trains, cabs, budgets and personalized travel ideas. Gemini API access is required for AI replies.
- **Travel Agency showcase:** Explore example Ooty & Coonoor, Kodaikanal and Mysuru packages, with indicative starting estimates and prompts to request detailed package suggestions.
- **Travel service guidance:** Hotel/stay recommendations, flight and train route guidance, cab/local transport ideas, and estimated package-cost breakdowns.
- **Trip planner:** The existing day-wise itinerary, weather snapshot, map and budget allocation remain available.

**Booking and pricing note:** Package prices on the homepage are illustrative sample estimates, not live quotes. The project does not currently connect to airline, railway, hotel or cab booking providers and does not make bookings or payments. Verify current prices, schedules and availability directly with providers.
