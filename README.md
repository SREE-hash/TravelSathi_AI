# ✈️ TravelSathi AI

**Your AI-powered smart travel planner**

TravelSathi AI is a Streamlit web application that helps you plan trips end-to-end. Enter your origin, destination, travel dates, budget, and interests — and get a personalized day-by-day itinerary powered by IBM Granite AI, live weather forecasts, a smart budget breakdown, booking assistance links, and cloud-saved trips.

---

## 🌟 Features

- **AI Itinerary Generator** — Generates a personalized day-by-day travel plan using IBM Granite via watsonx.ai
- **Budget Planner** — Breaks down your trip budget across accommodation, food, transport, activities, and an emergency fund
- **Weather Forecast** — Displays live current weather and a 16-day forecast for your destination using the Open-Meteo API (no API key required)
- **Booking Assistance** — Quick-access links for flights (Google Flights), trains (IRCTC), hotels (Booking.com), and cabs (Uber)
- **Save & Manage Trips** — Save complete trip plans to IBM Cloudant; view and delete saved trips anytime
- **Travel Chat Assistant** — An interactive AI chat interface powered by IBM Granite for asking travel questions, getting packing tips, local food suggestions, cultural advice, and more — with optional trip context from your current plan

---

## 🛠️ Tech Stack

| Layer       | Technology                          |
|-------------|-------------------------------------|
| Frontend    | Streamlit                           |
| AI Model    | IBM Granite via `ibm-watsonx-ai`    |
| Database    | IBM Cloudant via `ibmcloudant`      |
| Weather API | Open-Meteo (free, no key required)  |
| Language    | Python 3                            |

---

## 📁 Project Structure

```
TravelSathi/
├── app.py           # Main Streamlit app (UI + all pages)
├── granite.py       # IBM Granite AI integration
├── travel.py        # Itinerary logic & budget calculator
├── weather.py       # Open-Meteo weather API integration
├── database.py      # IBM Cloudant CRUD operations
├── requirements.txt # Python dependencies
├── .env.example     # Environment variable template
└── README.md
```

---

## ⚙️ Prerequisites

- Python 3.9 or higher
- An IBM Cloud account with:
  - **watsonx.ai** — project ID and API key
  - **IBM Cloudant** — instance URL and API key

---

## 🚀 Getting Started

**Step 1 — Clone the repository:**

```bash
git clone <repo-url>
cd Travelsathi
```

**Step 2 — Create and activate a virtual environment:**

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python -m venv venv
source venv/bin/activate
```

**Step 3 — Install dependencies:**

```bash
pip install -r requirements.txt
```

**Step 4 — Configure environment variables:**

Copy `.env.example` to `.env` and fill in your credentials:

```
WATSONX_API_KEY=your_watsonx_api_key
WATSONX_PROJECT_ID=your_project_id
WATSONX_URL=https://us-south.ml.cloud.ibm.com
GRANITE_MODEL_ID=ibm/granite-3-8b-instruct

CLOUDANT_URL=your_cloudant_url
CLOUDANT_APIKEY=your_cloudant_api_key
CLOUDANT_DATABASE=travelsathi_trips
```

**Step 5 — Run the app:**

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`.

---

## 🌐 Pages

| Page                       | Description                                                                                      |
|----------------------------|--------------------------------------------------------------------------------------------------|
| **Plan My Trip**           | Input form → AI-generated itinerary, budget breakdown, weather, and booking links                |
| **My Saved Trips**         | View, expand details, and delete previously saved trips from Cloudant                            |
| **Travel Chat Assistant**  | Interactive AI chat powered by IBM Granite — ask travel questions with your current trip as context |

---

## 📦 Dependencies

```
streamlit
ibm-watsonx-ai
python-dotenv
requests
ibmcloudant>=0.11.11
```

Install all with:

```bash
pip install -r requirements.txt
```

---

## 📝 Notes

- **Booking links** redirect to external providers (Google Flights, IRCTC, Booking.com, Uber). No bookings are made within the app itself.
- **AI itineraries** are AI-generated suggestions. Real prices and availability must be verified on the respective provider's website.
- **Weather forecasts** are limited to the 16-day window provided by the Open-Meteo API. Dates beyond that range will not have forecast data.
- **Travel Chat Assistant** does not confirm live bookings, real-time prices, or verified availability — it provides guidance and suggestions only.
- Chat history is kept for the current session only and is cleared when the browser tab is closed or the **Clear Chat** button is used.

---


