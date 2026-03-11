import pytest
from services.booking_service import BookingService
from models.booking_model import BookingResponse


@pytest.mark.smoke
def test_create_booking(booking_payload):

    response = BookingService.create_booking(booking_payload)

    assert response.status_code == 200

    data = response.json()

    validated = BookingResponse(**data)

    assert validated.bookingid > 0