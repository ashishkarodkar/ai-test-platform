# json_demo.py
# Purpose: Quick demo to verify configs are loaded correctly

from configs.settings import API_URL, API_KEY
from utils.json_utils import read_json, pretty_print_json
import os

def run_json_demo():

    """Run JSON demo for CLI or direct execution"""
    print(f"API_URL: {API_URL}")
    print(f"API_KEY: {API_KEY}")

    # Construct path relative to script
    base_dir = os.path.dirname(os.path.abspath(__file__))
    data_path = os.path.join(base_dir, "data", "sample.json")

    data = read_json(data_path)
    pretty_print_json(data)

# Allow running standalone
if __name__ == "__main__":
    run_json_demo()