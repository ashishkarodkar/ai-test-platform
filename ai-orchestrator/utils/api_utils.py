"""
api_utils.py
Brief: Reusable API utility for GET and POST requests with JSON support.
"""

import requests
from utils.json_utils import read_json, write_json, pretty_print_json
from configs.settings import API_URL, API_KEY

HEADERS = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {API_KEY}"
}


def get(endpoint: str, params: dict = None):
    """Send GET request to API_URL + endpoint and return JSON response."""
    url = f"{API_URL.rstrip('/')}/{endpoint.lstrip('/')}"
    response = requests.get(url, headers=HEADERS, params=params)
    response.raise_for_status()
    return response.json()


def post(endpoint: str, payload: dict = None):
    """Send POST request to API_URL + endpoint with JSON payload and return JSON response."""
    url = f"{API_URL.rstrip('/')}/{endpoint.lstrip('/')}"
    response = requests.post(url, headers=HEADERS, json=payload)
    response.raise_for_status()
    return response.json()
