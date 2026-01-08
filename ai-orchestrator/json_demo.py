# json_demo.py
# Purpose: Quick demo to verify configs are loaded correctly

from configs.settings import API_URL, API_KEY
from utils.json_utils import read_json, pretty_print_json

print(f"API_URL: {API_URL}")
print(f"API_KEY: {API_KEY}")

data = read_json("data/sample.json")
pretty_print_json(data)
