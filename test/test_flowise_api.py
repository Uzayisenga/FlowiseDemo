import os
import requests


FLOWISE_URL = os.getenv(
    "FLOWISE_URL",
    "http://localhost:3000"
)

CHATFLOW_ID = os.getenv("FLOWISE_CHATFLOW_ID")


def test_flowise_is_available():

    response = requests.get(
        FLOWISE_URL,
        timeout=10
    )

    assert response.status_code == 200


def test_flowise_generates_response():

    assert CHATFLOW_ID, "FLOWISE_CHATFLOW_ID is not configured"

    url = f"{FLOWISE_URL}/api/v1/prediction/{CHATFLOW_ID}"

    payload = {
        "question": """
        As a registered user,
        I want to reset my password using my email address,
        so that I can regain access to my account.
        """
    }

    response = requests.post(
        url,
        json=payload,
        timeout=60
    )

    print("URL:", url)
    print("STATUS:", response.status_code)
    print("RESPONSE:", response.text)

    assert response.status_code == 200