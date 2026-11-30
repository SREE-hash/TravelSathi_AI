
import os
from dotenv import load_dotenv
from ibm_watsonx_ai.foundation_models import ModelInference

# Load credentials from .env
load_dotenv()

API_KEY = os.getenv("WATSONX_API_KEY")
PROJECT_ID = os.getenv("WATSONX_PROJECT_ID")
WATSONX_URL = os.getenv("WATSONX_URL")
MODEL_ID = os.getenv("GRANITE_MODEL_ID")

# Check required configuration
if not all([API_KEY, PROJECT_ID, WATSONX_URL, MODEL_ID]):
    raise ValueError(
        "Missing IBM credentials. Check your .env file."
    )

# Configure IBM Granite
model = ModelInference(
    model_id=MODEL_ID,
    credentials={
        "apikey": API_KEY,
        "url": WATSONX_URL
    },
    project_id=PROJECT_ID
)

def get_granite_response(user_prompt):
    """
    Send a prompt to IBM Granite and return its response.
    """

    if not user_prompt or not user_prompt.strip():
        return "Please enter a question."

    try:
        messages = [
            {
                "role": "system",
                "content": (
                    "You are TravelSathi AI, a helpful and friendly "
                    "travel planning assistant. Help users plan trips "
                    "based on destinations, budgets, dates and interests. "
                    "Do not invent live prices, availability or bookings."
                )
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ]

        response = model.chat(messages=messages)

        answer = response["choices"][0]["message"]["content"]

        return answer

    except Exception as error:
        print("Granite API Error:", error)
        return "Sorry, I could not generate a response. Please try again."


# Test Granite independently
if __name__ == "__main__":
    prompt = (
        "Plan a 3-day trip from Kolkata to Darjeeling "
        "within a budget of 10000 rupees."
    )

    print("\nTravelSathi AI is generating your itinerary...\n")
    print(get_granite_response(prompt))
