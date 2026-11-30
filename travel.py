
from datetime import date
from granite import get_granite_response


def validate_trip_details(origin, destination, start_date, end_date, budget):
    """Validate the user's basic trip information."""

    if not origin.strip() or not destination.strip():
        raise ValueError("Starting location and destination are required.")

    try:
        start = date.fromisoformat(start_date)
        end = date.fromisoformat(end_date)
    except ValueError:
        raise ValueError("Dates must use YYYY-MM-DD format.")

    if end < start:
        raise ValueError("End date cannot be before start date.")

    if budget <= 0:
        raise ValueError("Budget must be greater than zero.")

    if start < date.today():
        raise ValueError("Start date cannot be in the past.")

    return (end - start).days + 1


def calculate_budget_breakdown(total_budget):
    """
    Create a suggested budget allocation.
    These are planning estimates, not live prices.
    """

    allocation = {
        "Accommodation": 35,
        "Transportation": 30,
        "Food": 20,
        "Sightseeing and activities": 10,
        "Emergency reserve": 5
    }

    breakdown = {
        category: round(total_budget * percentage / 100, 2)
        for category, percentage in allocation.items()
    }

    return breakdown


def generate_itinerary(
    origin,
    destination,
    start_date,
    end_date,
    budget,
    interests="Sightseeing and local food"
):
    """Generate a personalized travel itinerary using IBM Granite."""

    try:
        days = validate_trip_details(
            origin, destination, start_date, end_date, budget
        )

        budget_breakdown = calculate_budget_breakdown(budget)

        budget_text = "\n".join(
            f"- {category}: Rs. {amount}"
            for category, amount in budget_breakdown.items()
        )

        prompt = f"""
You are TravelSathi AI, a helpful and intelligent travel planner.

Create a personalized travel plan using these details:

Starting location: {origin}
Destination: {destination}
Start date: {start_date}
End date: {end_date}
Trip duration: {days} days
Total budget: Rs. {budget}
User interests: {interests}

Suggested budget allocation:
{budget_text}

Instructions:
1. Create a day-wise itinerary.
2. Suggest suitable sightseeing places.
3. Recommend transportation options.
4. Suggest local food and experiences.
5. Keep recommendations within the user's budget.
6. Mention practical travel tips.
7. Clearly label prices as estimates, not verified live prices.
8. Do not claim that hotels, transport or tickets are booked.
9. Do not invent real-time availability or current prices.
10. Organize the answer with clear headings.

If the budget is insufficient, explain this honestly.
"""

        return get_granite_response(prompt)

    except ValueError as error:
        return f"Invalid trip details: {error}"


# Test the travel planning module
if __name__ == "__main__":

    print("\nWelcome to TravelSathi AI!\n")

    itinerary = generate_itinerary(
        origin="Kolkata",
        destination="Darjeeling",
        start_date="2026-12-10",
        end_date="2026-12-12",
        budget=10000,
        interests="Mountains, sightseeing and local food"
    )

    print("\nYour Travel Plan:\n")
    print(itinerary)
