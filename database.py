
import os
from datetime import datetime, timezone

from dotenv import load_dotenv
from ibmcloudant.cloudant_v1 import CloudantV1
from ibm_cloud_sdk_core.authenticators import IAMAuthenticator


# Load environment variables from .env
load_dotenv()

CLOUDANT_URL = os.getenv("CLOUDANT_URL")
CLOUDANT_APIKEY = os.getenv("CLOUDANT_APIKEY")
DATABASE_NAME = os.getenv(
    "CLOUDANT_DATABASE",
    "travelsathi_trips"
)


# Check Cloudant credentials
if not CLOUDANT_URL or not CLOUDANT_APIKEY:
    raise ValueError(
        "Cloudant credentials are missing. "
        "Please check CLOUDANT_URL and CLOUDANT_APIKEY in .env"
    )


# Connect to IBM Cloudant
authenticator = IAMAuthenticator(CLOUDANT_APIKEY)

client = CloudantV1(
    authenticator=authenticator
)

client.set_service_url(CLOUDANT_URL)


# Create database if it does not exist
def ensure_database():

    try:
        client.get_database_information(
            db=DATABASE_NAME
        ).get_result()

        print("Cloudant database already exists.")

    except Exception as error:

        status_code = getattr(error, "code", None)

        if status_code == 404:

            client.put_database(
                db=DATABASE_NAME
            ).get_result()

            print("Cloudant database created successfully.")

        else:
            raise error


# Test Cloudant connection
def test_connection():

    try:
        ensure_database()

        print("Successfully connected to IBM Cloudant!")

        return True

    except Exception as error:

        print("Cloudant connection failed:", error)

        return False


# Save a travel plan
def save_trip(trip_data):

    try:
        trip_document = {
            "type": "travel_trip",
            "created_at": datetime.now(
                timezone.utc
            ).isoformat(),
            "trip_details": trip_data
        }

        response = client.post_document(
            db=DATABASE_NAME,
            document=trip_document
        ).get_result()

        trip_id = response.get("id")

        if not trip_id:
            raise Exception(
                "Cloudant did not return a document ID."
            )

        print("Trip saved successfully!")

        return trip_id

    except Exception as error:

        print("Error saving trip:", error)

        return None


# Retrieve one saved trip
def get_trip(trip_id):

    try:
        response = client.get_document(
            db=DATABASE_NAME,
            doc_id=trip_id
        ).get_result()

        return response

    except Exception as error:

        print("Error retrieving trip:", error)

        return None


# Retrieve all saved travel plans
def get_all_trips():

    try:
        response = client.post_all_docs(
            db=DATABASE_NAME,
            include_docs=True
        ).get_result()

        rows = response.get("rows", [])

        trips = []

        for row in rows:

            document = row.get("doc", {})

            if document.get("type") == "travel_trip":
                trips.append(document)

        return trips

    except Exception as error:

        print("Error retrieving saved trips:", error)

        return []


# Delete a saved trip
def delete_trip(trip_id):

    try:
        document = get_trip(trip_id)

        if not document:
            print("Trip not found.")
            return False

        client.delete_document(
            db=DATABASE_NAME,
            doc_id=trip_id,
            rev=document["_rev"]
        ).get_result()

        print("Trip deleted successfully!")

        return True

    except Exception as error:

        print("Error deleting trip:", error)

        return False


# Run connection test when this file is executed directly
if __name__ == "__main__":

    print("Testing IBM Cloudant connection...")

    if test_connection():
        print("TravelSathi AI database is ready!")
