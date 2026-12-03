# TravelSathi_AI

1. 📌 Project Title & Description
Title: TravelSathi AI ✈️
Tagline: "Your AI-powered smart travel planner"
One paragraph describing what the app does — plan trips, get AI-generated itineraries, weather forecasts, budget breakdowns, booking links, and save trips to the cloud.
2. 🌟 Features
List all major features:

AI Itinerary Generator — Uses IBM Granite (via watsonx.ai) to generate personalized day-by-day travel plans
Budget Planner — Breaks down trip budget across accommodation, food, transport, activities, and emergency fund
Weather Forecast — Live current weather + 16-day forecast using the Open-Meteo API (no API key needed)
Booking Assistance — Quick-access links for flights (Google Flights), trains (IRCTC), hotels (Booking.com), and cabs (Uber)
Save & Manage Trips — Save trips to IBM Cloudant NoSQL database; view and delete saved trips
3. 🛠️ Tech Stack
Layer	Technology
Frontend	Streamlit
AI Model	IBM Granite (via ibm-watsonx-ai)
Database	IBM Cloudant (ibmcloudant)
Weather API	Open-Meteo (free, no key required)
Language	Python 3
4. 📁 Project Structure
TravelSathi/
├── app.py           # Main Streamlit app (UI + pages)
├── granite.py       # IBM Granite AI integration
├── travel.py        # Itinerary logic & budget calculator
├── weather.py       # Open-Meteo weather API integration
├── database.py      # IBM Cloudant CRUD operations
├── requirements.txt # Python dependencies
├── .env.example     # Environment variable template
└── README.md

5. ⚙️ Prerequisites
Python 3.9+
An IBM Cloud account with:
watsonx.ai project and API key
IBM Cloudant instance and API key
6. 🚀 Getting Started
Step 1 — Clone the repo:

git clone <repo-url>
cd Travelsathi

Step 2 — Create a virtual environment:

python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # macOS/Linux

Step 3 — Install dependencies:

pip install -r requirements.txt

Step 4 — Set up environment variables:

Copy .env.example to .env and fill in your credentials:

WATSONX_API_KEY=your_watsonx_api_key
WATSONX_PROJECT_ID=your_project_id
WATSONX_URL=https://us-south.ml.cloud.ibm.com
GRANITE_MODEL_ID=ibm/granite-3-8b-instruct
CLOUDANT_URL=your_cloudant_url
CLOUDANT_APIKEY=your_cloudant_api_key
CLOUDANT_DATABASE=travelsathi_trips

Step 5 — Run the app:

streamlit run app.py

7. 🌐 Pages
Page	Description
Plan My Trip	Input form → AI itinerary, budget breakdown, weather, and booking links
My Saved Trips	View, expand, and delete previously saved trips from Cloudant
8. 📦 Dependencies
From requirements.txt:

streamlit
ibm-watsonx-ai
python-dotenv
requests
ibmcloudant>=0.11.11

9. 📝 Notes / Disclaimers
Booking links redirect to external providers (Google Flights, IRCTC, Booking.com, Uber) — no actual bookings are made within the app.
AI-generated itineraries are suggestions; real prices and availability must be verified externally.
Weather forecasts are limited to the 16-day Open-Meteo forecast window.
