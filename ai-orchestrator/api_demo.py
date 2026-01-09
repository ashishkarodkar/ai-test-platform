# api_demo.py
# Purpose: Demo API utility GET/POST wrapper

from utils.api_utils import get, post
from utils.json_utils import pretty_print_json

def run_api_demo():
    """Run API demo, handles GET and POST"""
    endpoint = "test-endpoint"  # Replace with real endpoint when ready

    # Demo GET
    try:
        response = get(endpoint)
        pretty_print_json(response)
    except Exception as e:
        print(f"GET request failed: {e}")

    # Demo POST
    payload = {"example": "data"}
    try:
        response = post(endpoint, payload)
        pretty_print_json(response)
    except Exception as e:
        print(f"POST request failed: {e}")

# Allow running standalone
if __name__ == "__main__":
    run_api_demo()
