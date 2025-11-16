"""
Anthropic client wrapper and initialization.
"""

from typing import Final
import anthropic

from .config import ANTHROPIC_API_KEY

_MISSING_KEY_MSG: Final[str] = (
    "ANTHROPIC_API_KEY is not set in the environment. "
    "Please export it before running the dataset pipeline."
)


def get_anthropic_client() -> anthropic.Anthropic:
    """
    Create and return an Anthropic client instance.
    
    Returns:
        Configured Anthropic client
        
    Raises:
        RuntimeError: If ANTHROPIC_API_KEY is not set
    """
    if not ANTHROPIC_API_KEY:
        raise RuntimeError(_MISSING_KEY_MSG)
    return anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

