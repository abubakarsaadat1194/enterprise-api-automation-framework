import requests
from utils.config import BASE_URL
from utils.logger import get_logger

logger = get_logger()


class BookingClient:

    @staticmethod
    def post(endpoint, payload=None, headers=None):

        url = f"{BASE_URL}{endpoint}"

        logger.info(f"REQUEST → POST {url}")
        logger.info(f"PAYLOAD → {payload}")

        response = requests.post(url, json=payload, headers=headers)

        logger.info(f"STATUS → {response.status_code}")
        logger.info(f"RESPONSE → {response.text}")

        return response


    @staticmethod
    def get(endpoint):

        url = f"{BASE_URL}{endpoint}"

        logger.info(f"REQUEST → GET {url}")

        response = requests.get(url)

        logger.info(f"STATUS → {response.status_code}")
        logger.info(f"RESPONSE → {response.text}")

        return response


    @staticmethod
    def put(endpoint, payload=None, headers=None):

        url = f"{BASE_URL}{endpoint}"

        logger.info(f"REQUEST → PUT {url}")
        logger.info(f"PAYLOAD → {payload}")

        response = requests.put(url, json=payload, headers=headers)

        logger.info(f"STATUS → {response.status_code}")
        logger.info(f"RESPONSE → {response.text}")

        return response


    @staticmethod
    def delete(endpoint, headers=None):

        url = f"{BASE_URL}{endpoint}"

        logger.info(f"REQUEST → DELETE {url}")

        response = requests.delete(url, headers=headers)

        logger.info(f"STATUS → {response.status_code}")
        logger.info(f"RESPONSE → {response.text}")

        return response