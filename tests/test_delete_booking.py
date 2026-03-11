from services.booking_service import BookingService


def test_delete_booking(booking_payload, auth_token):

    

    create_response = BookingService.create_booking(booking_payload)

    booking_id = create_response.json()["bookingid"]

   

    response = BookingService.delete_booking(booking_id, auth_token)

    

    assert response.status_code == 201