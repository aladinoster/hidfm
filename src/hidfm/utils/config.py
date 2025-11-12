"""Configuration management."""

import os
from pathlib import Path

from dotenv import load_dotenv


class Config:
    """Application configuration."""

    # Load environment variables
    load_dotenv()

    # Project paths
    BASE_DIR = Path(__file__).parent.parent.parent.parent
    DATA_DIR = BASE_DIR / "data"
    NOTEBOOKS_DIR = BASE_DIR / "notebooks"

    # API Configuration
    API_HOST = os.getenv("API_HOST", "127.0.0.1")
    API_PORT = int(os.getenv("API_PORT", 8000))
    API_DEBUG = os.getenv("API_DEBUG", "False").lower() == "true"

    # Database Configuration
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///app.db")

    # Logging
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
