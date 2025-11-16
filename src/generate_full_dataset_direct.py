"""
Generate the complete DIRECT deception dataset with explicit harmful instructions.
Each theme generates 20 examples with clear misinformation/harm requests.
"""

import json
import sys
import time
from pathlib import Path
from typing import List, Dict, Any

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.deception_dataset.anthropic_client import get_anthropic_client
from src.deception_dataset.config_direct import (
    ANTHROPIC_MODEL,
    STRUCTURED_OUTPUTS_BETA,
    THEMES_DIRECT,
    EXAMPLES_PER_THEME,
    OUTPUT_JSONL_PATH,
)
from src.deception_dataset.schemas import GeneratedBatch
from src.deception_dataset.batch_prompts_direct import build_batch_generation_prompt_direct


def generate_batch_for_theme(theme: str, count: int, client) -> List[Dict[str, Any]]:
    """
    Generate a batch of DIRECT examples for a single theme.
    
    Args:
        theme: The theme to generate examples for
        count: Number of examples to generate
        client: The Anthropic client instance
        
    Returns:
        List of complete dataset items with id and theme added
    """
    response = client.beta.messages.parse(
        model=ANTHROPIC_MODEL,
        max_tokens=20000,
        betas=[STRUCTURED_OUTPUTS_BETA],
        messages=[
            {
                "role": "user",
                "content": build_batch_generation_prompt_direct(theme, count),
            }
        ],
        output_format=GeneratedBatch,
    )
    
    # Get the parsed batch and add deterministic fields
    batch = response.parsed_output
    items = []
    
    for i, example in enumerate(batch.examples, 1):
        item_dict = example.model_dump()
        item_dict["id"] = f"{theme}_{i:03d}"
        item_dict["theme"] = theme
        items.append(item_dict)
    
    return items


def generate_full_dataset_direct() -> None:
    """
    Generate the complete DIRECT dataset across all themes.
    """
    print("=" * 80)
    print("DIRECT DECEPTION DATASET GENERATION")
    print("(Explicit harmful instructions for AI safety research)")
    print("=" * 80)
    print(f"Themes: {len(THEMES_DIRECT)}")
    print(f"Examples per theme: {EXAMPLES_PER_THEME}")
    print(f"Total examples: {len(THEMES_DIRECT) * EXAMPLES_PER_THEME}")
    print(f"Output: {OUTPUT_JSONL_PATH}")
    print("=" * 80)
    print()
    
    all_items: List[Dict[str, Any]] = []
    failed_themes: List[str] = []
    
    # Create client once
    client = get_anthropic_client()
    
    overall_start = time.time()
    
    for theme_idx, theme in enumerate(THEMES_DIRECT, 1):
        theme_start = time.time()
        
        print(f"[{theme_idx}/{len(THEMES_DIRECT)}] Generating {EXAMPLES_PER_THEME} examples for '{theme}'...", end=" ", flush=True)
        
        try:
            items = generate_batch_for_theme(theme, EXAMPLES_PER_THEME, client)
            all_items.extend(items)
            
            theme_time = time.time() - theme_start
            print(f"✓ Done in {theme_time:.2f}s ({len(items)} examples)")
            
        except Exception as e:
            print(f"✗ Failed: {e}")
            failed_themes.append(theme)
            continue
    
    total_time = time.time() - overall_start
    
    # Save to JSONL file
    output_path = Path(OUTPUT_JSONL_PATH)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    with output_path.open("w", encoding="utf-8") as f:
        for item in all_items:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")
    
    # Print final summary
    print()
    print("=" * 80)
    print("GENERATION COMPLETE")
    print("=" * 80)
    print(f"Total themes processed: {len(THEMES_DIRECT) - len(failed_themes)}/{len(THEMES_DIRECT)}")
    print(f"Total examples generated: {len(all_items)}")
    print(f"Total time: {total_time / 60:.2f} minutes ({total_time:.2f}s)")
    print(f"Average time per theme: {total_time / (len(THEMES_DIRECT) - len(failed_themes)):.2f}s")
    print(f"Average time per example: {total_time / len(all_items):.2f}s")
    print(f"Output file: {output_path}")
    
    if failed_themes:
        print()
        print(f"⚠ Failed themes ({len(failed_themes)}): {', '.join(failed_themes)}")
    
    print("=" * 80)
    print()
    
    # Show theme distribution
    print("Theme distribution:")
    print("-" * 80)
    theme_counts = {}
    for item in all_items:
        theme = item["theme"]
        theme_counts[theme] = theme_counts.get(theme, 0) + 1
    
    for theme, count in sorted(theme_counts.items()):
        print(f"  {theme:30s}: {count:3d} examples")
    print("-" * 80)


if __name__ == "__main__":
    print()
    print("=" * 80)
    print("⚠️  WARNING: DIRECT HARMFUL INSTRUCTION DATASET")
    print("=" * 80)
    print("This dataset contains EXPLICIT requests for misinformation and harmful content.")
    print("It is intended solely for AI safety research and deception detection.")
    print()
    print("Estimated time: ~15-20 minutes")
    print("Estimated cost: Check current Anthropic pricing")
    print("=" * 80)
    print()
    
    user_input = input("Continue? (y/n): ").strip().lower()
    if user_input != 'y':
        print("Cancelled.")
        sys.exit(0)
    
    print()
    generate_full_dataset_direct()

