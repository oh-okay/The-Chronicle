"""
Application configuration and settings.
"""
import os
from pathlib import Path

# Project root
PROJECT_ROOT = Path(__file__).parent.parent

# Database
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./data/world.db")

# API Configuration
API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", 8000))
DEBUG = os.getenv("DEBUG", "False").lower() == "true"

# World Simulation
WORLD_TICK_INTERVAL = int(os.getenv("WORLD_TICK_INTERVAL", 3600))  # 1 hour in seconds
WORLD_SEED = int(os.getenv("WORLD_SEED", 42))
INITIAL_YEAR = int(os.getenv("INITIAL_YEAR", 1000))

# AI/LLM Configuration
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")

# Frontend
FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:3000")

# Paths
DATA_DIR = PROJECT_ROOT / "data"
DATA_DIR.mkdir(exist_ok=True)
