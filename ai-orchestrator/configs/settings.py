"""
settings.py
Brief: Load project configs and secrets from .env file.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env (from ai-orchestrator root)
env_path = Path(__file__).parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

# Config variables
API_URL = os.getenv("API_URL", "http://localhost")
API_KEY = os.getenv("API_KEY", "no-key")
