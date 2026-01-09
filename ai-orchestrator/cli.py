"""
cli.py
Purpose: Command-line interface to run AI Test Utilities
Usage Examples:
  python cli.py --task generate-data
  python cli.py --task json-demo
  python cli.py --task api-demo
"""

import argparse
from test_data_generator import generate_test_data
from json_demo import run_json_demo
from api_demo import run_api_demo

def main():
    parser = argparse.ArgumentParser(description="AI Test Utilities CLI")
    parser.add_argument(
        "--task",
        type=str,
        required=True,
        choices=["generate-data", "json-demo", "api-demo"],
        help="Task to run"
    )
    args = parser.parse_args()

    if args.task == "generate-data":
        generate_test_data()
    elif args.task == "json-demo":
        run_json_demo()
    elif args.task == "api-demo":
        run_api_demo()
    else:
        print("Unknown task.")

if __name__ == "__main__":
    main()
