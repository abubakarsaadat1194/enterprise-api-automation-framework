from services.booking_service import BookingService


def test_get_booking(booking_payload):

    print("\nCreating booking to fetch later...")

    create_response = BookingService.create_booking(booking_payload)

    booking_id = create_response.json()["bookingid"]


    response = BookingService.get_booking(booking_id)

    

    assert response.status_code == 200