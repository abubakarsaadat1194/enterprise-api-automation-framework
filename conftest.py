import pytest
from faker import Faker
from services.booking_service import BookingService

fake = Faker()


@pytest.fixture
def auth_token():

    response = BookingService.create_token()

    return response.json()["token"]


@pytest.fixture
def booking_payload():

    payload = {
        "firstname": fake.first_name(),
        "lastname": fake.last_name(),
        "totalprice": fake.random_int(min=50, max=500),
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2024-03-01",
            "checkout": "2024-03-10"
        },
        "additionalneeds": "Breakfast"
    }

    return payload