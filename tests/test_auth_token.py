from services.booking_service import BookingService


def test_auth_token():

    response = BookingService.create_token()
    assert response.status_code == 200
    data = response.json()
    assert "token" in data