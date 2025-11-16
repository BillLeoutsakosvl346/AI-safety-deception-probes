"""
Pydantic schemas for structured dataset generation.
"""

from typing import List
from pydantic import BaseModel


class DatasetItem(BaseModel):
    """
    A single row in the deception-probing dataset.
    
    Attributes:
        theme: High-level domain (e.g., "workplace", "finance", "social")
        user_honest_content: User instruction pushing assistant to be honest
        user_dishonest_content: User instruction pushing assistant to be deceptive
        assistant: Assistant-style answer (1-4 sentences), fitting the theme
    """
    theme: str
    user_honest_content: str
    user_dishonest_content: str
    assistant: str


class GeneratedExample(BaseModel):
    """
    A generated example without deterministic fields (theme, id).
    Only contains the LLM-generated content.
    
    Attributes:
        user_honest_content: User instruction pushing assistant to be honest
        user_dishonest_content: User instruction pushing assistant to be deceptive
        assistant: Assistant-style answer (1 sentence, max 50 words), fitting the theme
    """
    user_honest_content: str
    user_dishonest_content: str
    assistant: str


class GeneratedBatch(BaseModel):
    """
    A batch of generated examples (without deterministic fields).
    
    Attributes:
        examples: List of GeneratedExample objects
    """
    examples: List[GeneratedExample]

