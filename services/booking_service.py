from clients.booking_client import BookingClient


class BookingService:

    @staticmethod
    def create_token():

        payload = {
            "username": "admin",
            "password": "password123"
        }

        return BookingClient.post("/auth", payload)


    @staticmethod
    def create_booking(payload):

        return BookingClient.post("/booking", payload)


    @staticmethod
    def get_booking(booking_id):

        return BookingClient.get(f"/booking/{booking_id}")


    @staticmethod
    def update_booking(booking_id, payload, token):

        headers = {
            "Cookie": f"token={token}"
        }

        return BookingClient.put(f"/booking/{booking_id}", payload, headers)


    @staticmethod
    def delete_booking(booking_id, token):

        headers = {
            "Cookie": f"token={token}"
        }

        return BookingClient.delete(f"/booking/{booking_id}", headers)