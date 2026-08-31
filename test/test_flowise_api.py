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

    url = f"{FLOWISE_URL}/api/v1/prediction/{CHATFLOW_ID}"

    payload = {
        "question": """
        As a registered user,
        I want to reset my password using my email address.
        """
    }

    response = requests.post(
        url,
        json=payload,
        timeout=60
    )

    assert response.status_code == 200

    result = response.json()

    assert result is not None