def validate_response(response):

    assert response is not None, \
        "Flowise returned no response"

    assert "test_cases" in response, \
        "Missing test_cases"

    test_cases = response["test_cases"]

    assert isinstance(test_cases, list), \
        "test_cases must be a list"

    assert len(test_cases) > 0, \
        "At least one test case is required"

    required_fields = {
        "id",
        "title",
        "priority",
        "preconditions",
        "steps",
        "expected_result"
    }

    for test_case in test_cases:

        missing = required_fields - test_case.keys()

        assert not missing, \
            f"Missing fields: {missing}"

    return True