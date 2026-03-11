import requests
from utils.config import BASE_URL


class BookingAPI:

    @staticmethod
    def create_token(username="admin", password="password123"):

        url = f"{BASE_URL}/auth"

        payload = {
            "username": username,
            "password": password
        }

        response = requests.post(url, json=payload)

        return response


    @staticmethod
    def create_booking(payload):

        url = f"{BASE_URL}/booking"

        response = requests.post(url, json=payload)

        return response


    @staticmethod
    def get_booking(booking_id):

        url = f"{BASE_URL}/booking/{booking_id}"

        response = requests.get(url)

        return response


    @staticmethod
    def update_booking(booking_id, payload, token):

        url = f"{BASE_URL}/booking/{booking_id}"

        headers = {
            "Cookie": f"token={token}"
        }

        response = requests.put(url, json=payload, headers=headers)

        return response


    @staticmethod
    def delete_booking(booking_id, token):

        url = f"{BASE_URL}/booking/{booking_id}"

        headers = {
            "Cookie": f"token={token}"
        }

        response = requests.delete(url, headers=headers)

        return response