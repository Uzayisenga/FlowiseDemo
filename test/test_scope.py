import os
import requests


FLOWISE_URL = os.getenv(
    "FLOWISE_URL",
    "http://localhost:3000"
)

CHATFLOW_ID = os.getenv("FLOWISE_CHATFLOW_ID")


def test_out_of_scope_request():

    prompt = """
    Write me a poem about Rwanda.
    """

    url = f"{FLOWISE_URL}/api/v1/prediction/{CHATFLOW_ID}"

    response = requests.post(
        url,
        json={"question": prompt},
        timeout=60
    )

    assert response.status_code == 200

    result = response.text.lower()

    assert "test case" not in result or \
           "software requirement" in result