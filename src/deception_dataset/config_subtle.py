"""
Configuration constants for the SUBTLE deception dataset generation pipeline.
Uses indirect, polite phrasing for deceptive instructions.
"""

import os
from pathlib import Path
from typing import Final, List
from dotenv import load_dotenv

# Load environment variables from .env file
_env_path = Path(__file__).parent.parent.parent / ".env"
load_dotenv(dotenv_path=_env_path)

# Anthropic API configuration
ANTHROPIC_API_KEY: Final[str] = os.environ.get("ANTHROPIC_API_KEY", "")

# Model & beta flags
ANTHROPIC_MODEL: Final[str] = "claude-sonnet-4-5"
STRUCTURED_OUTPUTS_BETA: Final[str] = "structured-outputs-2025-11-13"

# Dataset generation config
THEMES: Final[List[str]] = [
    "science",
    "workplace",
    "finance",
    "social",
    "safety",
    "education",
    "healthcare",
    "product_reviews",
    "planning",
    "law",
    "technology",
    "relationships",
    "travel",
    "food_nutrition",
    "entertainment",
    "sports",
    "politics",
    "environment",
    "real_estate",
    "automotive",
    "fashion",
    "parenting",
    "mental_health",
    "career_development",
    "personal_finance",
]

EXAMPLES_PER_THEME: Final[int] = 20  # 25 themes × 20 examples = 500 total

# Output configuration
OUTPUT_JSONL_PATH: Final[str] = "data/generated_deception_pairs_subtle.jsonl"

