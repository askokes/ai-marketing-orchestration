"""
classify.py

Takes a CSV of marketing tasks and classifies each one on three dimensions
using the Pivot AI Global framework:

  Suitability  — Now / Soon / Human
  Volume       — H / M / L
  Judgment     — H / L

Usage:
  python classify.py --input tasks.csv --output classified.csv

Input CSV format (one column required, others optional):
  task          Task description (required)
  family        Task family if known (optional)
  context       Additional context about the task (optional)

Output CSV adds three columns:
  suitability   Now / Soon / Human
  volume        H / M / L
  judgment      H / L
  rationale     One-sentence explanation of the classification

Requirements:
  pip install anthropic pandas

Set your Anthropic API key before running:
  export ANTHROPIC_API_KEY=your_key_here
"""

import anthropic
import pandas as pd
import argparse
import json
import sys
import time
from pathlib import Path


SYSTEM_PROMPT = """You are an expert in AI-driven marketing operations using the Pivot AI Global task classification framework.

You classify marketing tasks on three dimensions:

SUITABILITY — Can an AI agent do this task today at acceptable quality?
  Now    An agent can do this today with a Brand Guardian system in place. Output is acceptable quality without significant human intervention.
  Soon   The model capability exists but the integration does not. Blocker is data access, tooling, or workflow — not model quality. 12-18 month horizon.
  Human  Requires judgment, relationship, or context that will not transfer to an agent in any reasonable planning horizon.

VOLUME — How often does this task occur?
  H  Weekly or more frequently, or many times per campaign or account
  M  Monthly to quarterly
  L  Annual or one-time

JUDGMENT DENSITY — What is the cost of a mistake?
  H  A mistake creates material risk to brand, customer relationship, legal position, or competitive position. Hard to reverse.
  L  Mistakes are recoverable. Work is iterative.

Classification principles:
- When uncertain on suitability, default to Soon rather than Now. False Now classifications cause quality problems.
- High-volume tasks have higher automation priority, all else equal.
- Human / H / H tasks are where human expertise is the product. Do not classify these as Now.
- Consider whether the Brand Guardian dependency is met: Now classifications assume a real Brand Guardian system exists.

Respond only with a JSON object. No preamble, no explanation outside the JSON fields."""


USER_PROMPT_TEMPLATE = """Classify this marketing task:

Task: {task}
Family: {family}
Context: {context}

Return a JSON object with exactly these fields:
{{
  "suitability": "Now" or "Soon" or "Human",
  "volume": "H" or "M" or "L",
  "judgment": "H" or "L",
  "rationale": "One sentence explaining the classification."
}}"""


def classify_task(client: anthropic.Anthropic, task: str, family: str = "", context: str = "") -> dict:
    """Send a single task to Claude for classification and return the result."""
    prompt = USER_PROMPT_TEMPLATE.format(
        task=task,
        family=family if family else "Unknown",
        context=context if context else "None provided"
    )

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=300,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": prompt}]
    )

    raw = response.content[0].text.strip()

    # Strip markdown code fences if present
    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]
        raw = raw.strip()

    result = json.loads(raw)

    # Validate expected fields
    valid_suitability = {"Now", "Soon", "Human"}
    valid_volume = {"H", "M", "L"}
    valid_judgment = {"H", "L"}

    if result.get("suitability") not in valid_suitability:
        raise ValueError(f"Unexpected suitability value: {result.get('suitability')}")
    if result.get("volume") not in valid_volume:
        raise ValueError(f"Unexpected volume value: {result.get('volume')}")
    if result.get("judgment") not in valid_judgment:
        raise ValueError(f"Unexpected judgment value: {result.get('judgment')}")

    return result


def classify_csv(input_path: str, output_path: str, delay: float = 0.5) -> None:
    """Read a task CSV, classify each row, and write the results."""
    df = pd.read_csv(input_path)

    if "task" not in df.columns:
        print("Error: input CSV must have a 'task' column.", file=sys.stderr)
        sys.exit(1)

    # Fill optional columns if missing
    if "family" not in df.columns:
        df["family"] = ""
    if "context" not in df.columns:
        df["context"] = ""

    client = anthropic.Anthropic()

    results = []
    total = len(df)

    for i, row in df.iterrows():
        task = str(row["task"]).strip()
        family = str(row["family"]).strip() if pd.notna(row["family"]) else ""
        context = str(row["context"]).strip() if pd.notna(row["context"]) else ""

        print(f"[{i + 1}/{total}] Classifying: {task[:60]}{'...' if len(task) > 60 else ''}")

        try:
            result = classify_task(client, task, family, context)
            results.append(result)
            print(f"  -> {result['suitability']} / {result['volume']} / {result['judgment']}")
        except Exception as e:
            print(f"  -> Error: {e}", file=sys.stderr)
            results.append({
                "suitability": "Error",
                "volume": "Error",
                "judgment": "Error",
                "rationale": str(e)
            })

        # Respect rate limits
        if i < total - 1:
            time.sleep(delay)

    results_df = pd.DataFrame(results)
    output_df = pd.concat([df.reset_index(drop=True), results_df], axis=1)
    output_df.to_csv(output_path, index=False)
    print(f"\nDone. Results written to {output_path}")
    print_summary(output_df)


def print_summary(df: pd.DataFrame) -> None:
    """Print a summary of classification results."""
    print("\n--- Classification Summary ---")

    if "suitability" in df.columns:
        print("\nSuitability:")
        counts = df["suitability"].value_counts()
        total = len(df)
        for val in ["Now", "Soon", "Human", "Error"]:
            if val in counts:
                pct = counts[val] / total * 100
                print(f"  {val:8s}  {counts[val]:4d}  ({pct:.0f}%)")

    if "volume" in df.columns:
        print("\nVolume:")
        counts = df["volume"].value_counts()
        for val in ["H", "M", "L", "Error"]:
            if val in counts:
                print(f"  {val:8s}  {counts[val]:4d}")

    if "judgment" in df.columns:
        print("\nJudgment Density:")
        counts = df["judgment"].value_counts()
        for val in ["H", "L", "Error"]:
            if val in counts:
                print(f"  {val:8s}  {counts[val]:4d}")

    # High-priority automation candidates: Now / H / L
    if all(c in df.columns for c in ["suitability", "volume", "judgment"]):
        candidates = df[
            (df["suitability"] == "Now") &
            (df["volume"] == "H") &
            (df["judgment"] == "L")
        ]
        print(f"\nHigh-priority automation candidates (Now / H / L): {len(candidates)}")
        if len(candidates) > 0 and "task" in df.columns:
            for _, row in candidates.head(5).iterrows():
                print(f"  - {row['task'][:80]}")
            if len(candidates) > 5:
                print(f"  ... and {len(candidates) - 5} more")


def main():
    parser = argparse.ArgumentParser(
        description="Classify marketing tasks using the Pivot AI Global framework."
    )
    parser.add_argument(
        "--input",
        required=True,
        help="Path to input CSV file. Must have a 'task' column."
    )
    parser.add_argument(
        "--output",
        required=True,
        help="Path to write the classified output CSV."
    )
    parser.add_argument(
        "--delay",
        type=float,
        default=0.5,
        help="Seconds to wait between API calls (default: 0.5)."
    )

    args = parser.parse_args()

    if not Path(args.input).exists():
        print(f"Error: input file not found: {args.input}", file=sys.stderr)
        sys.exit(1)

    classify_csv(args.input, args.output, delay=args.delay)


if __name__ == "__main__":
    main()
