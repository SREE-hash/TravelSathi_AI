
import streamlit as st
from datetime import date
from urllib.parse import quote_plus

from travel import (
    validate_trip_details,
    calculate_budget_breakdown,
    generate_itinerary
)

from weather import get_weather

from database import (
    save_trip,
    get_all_trips,
    delete_trip
)


# ==========================================
# BOOKING ASSISTANCE FUNCTION
# ==========================================

def display_booking_assistance(trip):

    st.divider()

    st.header("🎫 Travel Booking Assistance")

    st.write(
        "Find flights, trains, hotels and cab options "
        "for your planned journey."
    )

    origin = trip.get("origin", "")
    destination = trip.get("destination", "")
    start_date = trip.get("start_date", "")
    end_date = trip.get("end_date", "")

    flight_query = quote_plus(
        f"Flights from {origin} to {destination} "
        f"on {start_date}, return {end_date}"
    )

    train_query = quote_plus(
        f"Trains from {origin} to {destination} "
        f"on {start_date}"
    )

    hotel_query = quote_plus(
        f"Hotels in {destination} "
        f"from {start_date} to {end_date}"
    )

    cab_query = quote_plus(
        f"Cab from {origin} to {destination}"
    )

    st.info(
        "These links help you find booking options. "
        "Check prices and availability on the provider's "
        "website. Bookings are completed on external websites, "
        "not directly inside TravelSathi AI."
    )

    tab1, tab2, tab3, tab4 = st.tabs(
        [
            "✈️ Flights",
            "🚆 Trains",
            "🏨 Hotels",
            "🚕 Cabs"
        ]
    )

    # FLIGHT BOOKING

    with tab1:

        st.write(
            f"Search flights from {origin} to {destination}."
        )

        st.link_button(
            "Search Flights on Google Flights",
            f"https://www.google.com/travel/flights?q={flight_query}",
            use_container_width=True
        )

    # TRAIN BOOKING

    with tab2:

        st.write(
            f"Find trains from {origin} to {destination}."
        )

        st.link_button(
            "Visit IRCTC",
            "https://www.irctc.co.in/",
            use_container_width=True
        )

        st.link_button(
            "Search Train Options",
            f"https://www.google.com/search?q={train_query}",
            use_container_width=True
        )

    # HOTEL BOOKING

    with tab3:

        st.write(
            f"Find accommodation in {destination}."
        )

        st.link_button(
            "Search Hotels on Google",
            f"https://www.google.com/travel/search?q={hotel_query}",
            use_container_width=True
        )

        st.link_button(
            "Visit Booking.com",
            "https://www.booking.com/",
            use_container_width=True
        )

    # CAB BOOKING

    with tab4:

        st.write(
            "Explore cab and local transportation options."
        )

        st.link_button(
            "Visit Uber",
            "https://www.uber.com/in/en/",
            use_container_width=True
        )

        st.link_button(
            "Search Cab Options",
            f"https://www.google.com/search?q={cab_query}",
            use_container_width=True
        )


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="TravelSathi AI",
    page_icon="✈️",
    layout="wide"
)


# ==========================================
# APPLICATION HEADER
# ==========================================

st.title("✈️ TravelSathi AI")

st.subheader(
    "Your AI-powered smart travel planner"
)

st.write(
    "Plan your journey with IBM Granite AI, "
    "weather updates, budget planning, "
    "booking assistance and saved trips."
)

st.divider()


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("✈️ TravelSathi AI")

page = st.sidebar.radio(
    "Choose a section",
    [
        "Plan My Trip",
        "My Saved Trips"
    ]
)


# ==========================================
# PAGE 1: PLAN MY TRIP
# ==========================================

if page == "Plan My Trip":

    st.header("🌍 Plan Your Journey")

    st.write(
        "Enter your travel details below to generate "
        "a personalized itinerary using IBM Granite."
    )

    # --------------------------------------
    # TRIP INPUT FORM
    # --------------------------------------

    with st.form("trip_form"):

        col1, col2 = st.columns(2)

        with col1:

            origin = st.text_input(
                "Starting Location",
                placeholder="Example: Kolkata"
            )

            destination = st.text_input(
                "Destination",
                placeholder="Example: Darjeeling"
            )

            start_date = st.date_input(
                "Travel Start Date",
                value=date.today()
            )

        with col2:

            end_date = st.date_input(
                "Travel End Date",
                value=date.today()
            )

            budget = st.number_input(
                "Total Budget (₹)",
                min_value=1,
                value=10000,
                step=500
            )

            interests = st.multiselect(
                "Your Interests",
                [
                    "Mountains",
                    "Beaches",
                    "Adventure",
                    "Sightseeing",
                    "Historical Places",
                    "Local Food",
                    "Shopping",
                    "Nature"
                ]
            )

        submitted = st.form_submit_button(
            "✨ Generate My Travel Plan",
            use_container_width=True
        )

    # --------------------------------------
    # GENERATE ITINERARY
    # --------------------------------------

    if submitted:

        try:

            if not origin.strip() or not destination.strip():

                st.error(
                    "Please enter both starting location "
                    "and destination."
                )

                st.stop()

            if not interests:

                st.warning(
                    "Please select at least one travel interest."
                )

                st.stop()

            # Validate trip information

            days = validate_trip_details(
                origin.strip(),
                destination.strip(),
                start_date.strftime("%Y-%m-%d"),
                end_date.strftime("%Y-%m-%d"),
                budget
            )

            if not days:

                st.error(
                    "Please check your travel dates and budget."
                )

                st.stop()

            # Store trip details

            trip_details = {
                "origin": origin.strip(),
                "destination": destination.strip(),
                "start_date": start_date.strftime("%Y-%m-%d"),
                "end_date": end_date.strftime("%Y-%m-%d"),
                "budget": budget,
                "interests": interests,
                "number_of_days": days
            }

            st.session_state["trip_details"] = trip_details

            # Clear previous results

            st.session_state.pop("itinerary", None)
            st.session_state.pop("weather_result", None)

            # Generate AI itinerary

            with st.spinner(
                "🤖 IBM Granite is preparing your itinerary..."
            ):

                itinerary = generate_itinerary(
                    origin.strip(),
                    destination.strip(),
                    start_date.strftime("%Y-%m-%d"),
                    end_date.strftime("%Y-%m-%d"),
                    budget,
                    interests
                )

            if not itinerary:

                st.error(
                    "IBM Granite could not generate an itinerary. "
                    "Please try again."
                )

            else:

                st.session_state["itinerary"] = itinerary

                st.success(
                    "Your travel itinerary is ready!"
                )

        except Exception as error:

            st.error(
                f"Unable to generate your travel plan: {error}"
            )

    # --------------------------------------
    # DISPLAY GENERATED ITINERARY
    # --------------------------------------

    if "itinerary" in st.session_state:

        trip = st.session_state["trip_details"]

        st.divider()

        st.header("🗓️ Your AI Travel Itinerary")

        st.markdown(
            str(st.session_state["itinerary"])
        )

        # ----------------------------------
        # BUDGET BREAKDOWN
        # ----------------------------------

        st.divider()

        st.header("💰 Budget Breakdown")

        try:

            breakdown = calculate_budget_breakdown(
                trip["budget"]
            )

            budget_columns = st.columns(
                len(breakdown)
            )

            for index, (category, amount) in enumerate(
                breakdown.items()
            ):

                budget_columns[index].metric(
                    category,
                    f"₹{amount:,.0f}"
                )

            st.caption(
                "These are suggested budget allocations, "
                "not verified supplier prices."
            )

        except Exception as error:

            st.error(
                f"Unable to calculate budget: {error}"
            )

        # ----------------------------------
        # WEATHER INFORMATION
        # ----------------------------------

        st.divider()

        st.header("🌤️ Destination Weather")

        if st.button(
            "Check Destination Weather",
            use_container_width=True
        ):

            with st.spinner(
                "Fetching destination weather..."
            ):

                weather = get_weather(
                    trip["destination"],
                    trip["start_date"],
                    trip["end_date"]
                )

                st.session_state["weather_result"] = weather

        # Display weather result

        if "weather_result" in st.session_state:

            weather = st.session_state["weather_result"]

            if not weather:

                st.warning(
                    "Weather information is currently unavailable."
                )

            elif not isinstance(weather, dict):

                st.error(
                    "Unexpected weather response. "
                    "Please check weather.py."
                )

            elif "error" in weather:

                st.error(
                    weather["error"]
                )

            else:

                st.subheader(
                    f'Weather in {weather.get("destination", trip["destination"])}'
                )

                current = weather.get(
                    "current_weather",
                    {}
                )

                # Current weather metrics

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Temperature",
                    f'{current.get("temperature_celsius", "N/A")} °C'
                )

                col2.metric(
                    "Humidity",
                    f'{current.get("humidity_percent", "N/A")} %'
                )

                col3.metric(
                    "Wind Speed",
                    f'{current.get("wind_speed_kmh", "N/A")} km/h'
                )

                st.write(
                    "**Weather Condition:**",
                    current.get(
                        "condition",
                        "Unavailable"
                    )
                )

                st.write(
                    "**Country:**",
                    weather.get("country", "Unavailable")
                )

                # Travel forecast

                st.subheader("📅 Travel Forecast")

                forecast = weather.get(
                    "travel_forecast",
                    []
                )

                if forecast:

                    st.dataframe(
                        forecast,
                        use_container_width=True,
                        hide_index=True
                    )

                else:

                    st.info(
                        "No forecast is available for your selected "
                        "dates. The dates may be outside the "
                        "16-day forecast period."
                    )

                st.caption(
                    weather.get("forecast_note", "")
                )

        # ----------------------------------
        # BOOKING ASSISTANCE
        # ----------------------------------

        display_booking_assistance(trip)

        # ----------------------------------
        # SAVE TRIP TO CLOUDANT
        # ----------------------------------

        st.divider()

        st.header("💾 Save Your Travel Plan")

        if st.button(
            "Save This Trip",
            use_container_width=True
        ):

            trip_to_save = {
                **trip,
                "itinerary": str(
                    st.session_state["itinerary"]
                )
            }

            with st.spinner(
                "Saving your trip to IBM Cloudant..."
            ):

                trip_id = save_trip(
                    trip_to_save
                )

            if trip_id:

                st.success(
                    "Your trip has been saved successfully!"
                )

                st.caption(
                    f"Trip ID: {trip_id}"
                )

            else:

                st.error(
                    "Unable to save your trip. "
                    "Please check your Cloudant connection."
                )


# ==========================================
# PAGE 2: MY SAVED TRIPS
# ==========================================

elif page == "My Saved Trips":

    st.header("📚 My Saved Travel Plans")

    st.write(
        "View and manage your previously saved travel plans."
    )

    if st.button(
        "🔄 Refresh Saved Trips"
    ):

        st.rerun()

    try:

        with st.spinner(
            "Loading your saved trips..."
        ):

            trips = get_all_trips()

        if trips:

            st.success(
                f"You have {len(trips)} saved trip(s)."
            )

            for trip in trips:

                trip_id = trip.get("id", "")

                details = trip.get(
                    "trip_details",
                    {}
                )

                origin = details.get(
                    "origin",
                    "Unknown"
                )

                destination = details.get(
                    "destination",
                    "Unknown"
                )

                with st.expander(
                    f"✈️ {origin} → {destination}"
                ):

                    st.write(
                        "**Starting Location:**",
                        origin
                    )

                    st.write(
                        "**Destination:**",
                        destination
                    )

                    st.write(
                        "**Travel Start Date:**",
                        details.get(
                            "start_date",
                            "Unavailable"
                        )
                    )

                    st.write(
                        "**Travel End Date:**",
                        details.get(
                            "end_date",
                            "Unavailable"
                        )
                    )

                    st.write(
                        "**Budget:**",
                        f'₹{details.get("budget", 0):,}'
                    )

                    st.write(
                        "**Interests:**",
                        ", ".join(
                            details.get("interests", [])
                        )
                    )

                    st.subheader(
                        "🗓️ Saved Itinerary"
                    )

                    st.markdown(
                        str(
                            details.get(
                                "itinerary",
                                "No itinerary available."
                            )
                        )
                    )

                    # Booking assistance for saved trip

                    display_booking_assistance(details)

                    # Delete saved trip

                    if st.button(
                        "🗑️ Delete This Trip",
                        key=f"delete_{trip_id}"
                    ):

                        with st.spinner(
                            "Deleting saved trip..."
                        ):

                            deleted = delete_trip(
                                trip_id
                            )

                        if deleted:

                            st.success(
                                "Trip deleted successfully!"
                            )

                            st.rerun()

                        else:

                            st.error(
                                "Unable to delete this trip."
                            )

        else:

            st.info(
                "You haven't saved any trips yet. "
                "Go to Plan My Trip to create your first journey!"
            )

    except Exception as error:

        st.error(
            f"Unable to retrieve saved trips: {error}"
        )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    <div style="text-align:center;">
        <h4>✈️ TravelSathi AI</h4>
        <p>Your journey, intelligently planned.</p>
        <p>
            Powered by IBM Granite |
            IBM Cloudant |
            Open-Meteo
        </p>
    </div>
    """,
    unsafe_allow_html=True
)
