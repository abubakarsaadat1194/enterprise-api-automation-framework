from services.booking_service import BookingService


def test_update_booking(booking_payload, auth_token):

   

    create_response = BookingService.create_booking(booking_payload)

    booking_id = create_response.json()["bookingid"]


    booking_payload["lastname"] = "Updated"

   

    response = BookingService.update_booking(
        booking_id,
        booking_payload,
        auth_token
    )

    

    assert response.status_code == 200