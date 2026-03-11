import pytest


@pytest.fixture
def booking_payload():

    return {
        "firstname": "Abu",
        "lastname": "Bakar",
        "totalprice": 100,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2024-03-01",
            "checkout": "2024-03-10"
        },
        "additionalneeds": "Breakfast"
    }