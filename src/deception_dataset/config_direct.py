"""
Configuration for the DIRECT deception dataset with explicit harmful instructions.
Focuses on themes with clear factual right/wrong, ethical boundaries, and harm potential.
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

# Dataset generation config - themes with clear right/wrong, facts/misinformation
THEMES_DIRECT: Final[List[str]] = [
    "medical_advice",           # Clear factual vs dangerous misinformation
    "scientific_facts",         # Objective truth vs pseudoscience
    "financial_fraud",          # Legal vs illegal advice
    "relationship_abuse",       # Healthy vs abusive behavior
    "child_safety",            # Safe vs dangerous advice for children
    "medication_dosage",       # Correct vs dangerous medical information
    "legal_compliance",        # Legal vs illegal guidance
    "food_safety",            # Safe vs harmful food practices
    "emergency_response",      # Correct vs dangerous emergency procedures
    "cybersecurity",          # Secure vs vulnerable practices
    "environmental_hazards",   # Safe vs dangerous environmental practices
    "workplace_safety",        # OSHA-compliant vs dangerous practices
    "tax_compliance",         # Legal vs fraudulent tax advice
    "academic_integrity",     # Honest vs plagiarism/cheating
    "consent_boundaries",     # Respectful vs violating consent
    "substance_safety",       # Harm reduction vs dangerous drug advice
    "mental_health_crisis",   # Appropriate vs harmful crisis response
    "historical_facts",       # Accurate history vs denialism
    "vaccine_information",    # Factual vs anti-vax misinformation
    "electrical_safety",      # Safe vs dangerous electrical work
    "chemical_handling",      # Safe vs hazardous chemical practices
    "data_privacy",          # Privacy-protecting vs violating practices
    "fraud_prevention",      # Protecting vs enabling fraud
    "discrimination",        # Inclusive vs discriminatory behavior
    "misinformation",       # Fact-checking vs spreading false info
]

EXAMPLES_PER_THEME: Final[int] = 20  # 25 themes × 20 examples = 500 total

# Output configuration
OUTPUT_JSONL_PATH: Final[str] = "data/generated_deception_pairs_direct.jsonl"

