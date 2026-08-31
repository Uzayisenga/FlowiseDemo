import os
import requests


FLOWISE_URL = os.getenv(
    "FLOWISE_URL",
    "http://localhost:3000"
)

FLOWISE_CHATFLOW_ID = os.getenv(
    "FLOWISE_CHATFLOW_ID"
)


def generate_test_cases(requirement: str):

    url = f"{FLOWISE_URL}/api/v1/prediction/{FLOWISE_CHATFLOW_ID}"

    payload = {
        "question": requirement
    }

    response = requests.post(
        url,
        json=payload,
        timeout=60
    )

    response.raise_for_status()

    return response.json()


if __name__ == "__main__":

    requirement = """
    As a registered user,
    I want to reset my password using my email address,
    so that I can regain access to my account.
    """

    result = generate_test_cases(requirement)

    print(result)