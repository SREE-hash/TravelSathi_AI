
from database import (
    ensure_database,
    save_trip,
    get_trip,
    get_all_trips,
    delete_trip
)

# 1. Make sure database exists
ensure_database()

# 2. Create sample trip details
sample_trip = {
    "origin": "Kolkata",
    "destination": "Darjeeling",
    "start_date": "2026-12-10",
    "end_date": "2026-12-12",
    "budget": 10000,
    "interests": ["Mountains", "Sightseeing", "Local food"]
}

# 3. Save the trip
print("\nSaving sample trip...")
trip_id = save_trip(sample_trip)

if trip_id:
    print("Saved trip ID:", trip_id)

    # 4. Retrieve the saved trip
    print("\nRetrieving saved trip...")
    saved_trip = get_trip(trip_id)
    print(saved_trip)

    # 5. Retrieve all saved trips
    print("\nRetrieving all saved trips...")
    all_trips = get_all_trips()
    print("Number of saved trips:", len(all_trips))

    # 6. Delete the sample test trip
    print("\nDeleting sample test trip...")
    deleted = delete_trip(trip_id)
    print("Test trip deleted:", deleted)

else:
    print("Trip could not be saved. Check the error above.")
