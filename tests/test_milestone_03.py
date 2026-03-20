"""
Milestone 3: Data Processing (40 points)
=========================================

This milestone verifies that the student has:
1. Interacted with multiple feeds
2. Converted string values to float
3. Used statistics functions (mean, min, max)
4. Produced formatted console output

These tests use regex analysis on rest_client.py.
No HTTP requests are made. No student code is imported.
"""

import re
from pathlib import Path

import pytest


# ---------------------------------------------------------------------------
# Helper: Get repository root
# ---------------------------------------------------------------------------
def get_repo_root():
    """Find the repository root by looking for .github folder."""
    current = Path(__file__).parent.parent
    if (current / ".github").exists():
        return current
    return current


REPO_ROOT = get_repo_root()


# ---------------------------------------------------------------------------
# Test 3.1: Multiple Feeds (10 points)
# ---------------------------------------------------------------------------
def test_multiple_feeds():
    """
    Verify that the script interacts with more than one feed.

    Expected: At least 2 different feed references (temperature AND humidity)

    Suggestion: Interact with multiple feeds:
        for feed_key in ['temperature', 'humidity']:
            response = requests.get(f'{BASE_URL}/feeds/{feed_key}/data', headers=HEADERS)
    """
    script_path = REPO_ROOT / "rest_client.py"

    if not script_path.exists():
        pytest.skip("rest_client.py not found")

    content = script_path.read_text().lower()

    feed_indicators = [
        "temperature" in content,
        "humidity" in content or "humidite" in content,
    ]

    feed_count = sum(feed_indicators)

    assert feed_count >= 2, (
        f"\n\n"
        f"Expected: At least 2 different feed references\n"
        f"Actual: Found {feed_count} feed type(s)\n\n"
        f"Suggestion: Interact with multiple feeds:\n"
        f"  for feed_key in ['temperature', 'humidity']:\n"
        f"      response = requests.get(\n"
        f"          f'{{BASE_URL}}/feeds/{{feed_key}}/data',\n"
        f"          headers=HEADERS\n"
        f"      )\n"
        f"\n"
        f"Adafruit IO best practice: one feed per sensor value.\n"
    )


# ---------------------------------------------------------------------------
# Test 3.2: Float Conversion (10 points)
# ---------------------------------------------------------------------------
def test_float_conversion():
    """
    Verify that string values are converted to float.

    Expected: float() near data/value access patterns

    WHY THIS MATTERS:
    Adafruit IO REST API returns ALL values as strings.
    'value': '22.5' (string, not float!)
    You must convert before doing math.

    Suggestion: Convert values:
        values = [float(p['value']) for p in data_points]
    """
    script_path = REPO_ROOT / "rest_client.py"

    if not script_path.exists():
        pytest.skip("rest_client.py not found")

    content = script_path.read_text()

    has_float = re.search(r'float\s*\(', content)

    assert has_float, (
        f"\n\n"
        f"Expected: float() conversion for data values\n"
        f"Actual: No float() conversion found\n\n"
        f"WHY THIS MATTERS:\n"
        f"  Adafruit IO returns ALL values as strings!\n"
        f"  {{'value': '22.5'}} -- note the quotes around 22.5\n"
        f"  You must convert to float before doing math.\n\n"
        f"Suggestion: Convert values:\n"
        f"  values = [float(p['value']) for p in data_points]\n"
    )


# ---------------------------------------------------------------------------
# Test 3.3: Statistics Usage (10 points)
# ---------------------------------------------------------------------------
def test_statistics_usage():
    """
    Verify that statistics functions are used.

    Expected: 'from statistics import' or 'import statistics'
              AND at least one of: mean(, min(, max(

    Suggestion: Use statistics module:
        from statistics import mean
        print(f'Moyenne: {mean(values):.2f}')
    """
    script_path = REPO_ROOT / "rest_client.py"

    if not script_path.exists():
        pytest.skip("rest_client.py not found")

    content = script_path.read_text()

    has_stats_import = bool(re.search(
        r'from\s+statistics\s+import|import\s+statistics', content
    ))

    has_stat_function = bool(re.search(
        r'\bmean\s*\(|\bmin\s*\(|\bmax\s*\(', content
    ))

    assert has_stats_import and has_stat_function, (
        f"\n\n"
        f"Expected: statistics module imported AND statistical functions used\n"
        f"Actual: stats import={'found' if has_stats_import else 'MISSING'}, "
        f"stat functions={'found' if has_stat_function else 'MISSING'}\n\n"
        f"Suggestion: Use the statistics module:\n"
        f"  from statistics import mean\n"
        f"\n"
        f"  values = [float(p['value']) for p in data_points]\n"
        f"  print(f'Moyenne: {{mean(values):.2f}}')\n"
        f"  print(f'Min: {{min(values):.2f}}')\n"
        f"  print(f'Max: {{max(values):.2f}}')\n"
    )


# ---------------------------------------------------------------------------
# Test 3.4: Formatted Output (10 points)
# ---------------------------------------------------------------------------
def test_formatted_output():
    """
    Verify that output includes formatted statistical results.

    Expected: f-strings or format patterns with statistical labels

    Suggestion: Format your output:
        print(f'Moyenne: {mean(values):.2f}')
        print(f'Min: {min(values):.2f}')
        print(f'Max: {max(values):.2f}')
    """
    script_path = REPO_ROOT / "rest_client.py"

    if not script_path.exists():
        pytest.skip("rest_client.py not found")

    content = script_path.read_text().lower()

    # Check for at least 2 statistical labels in formatted output
    stat_labels = [
        "moyenne" in content or "mean" in content,
        "min" in content,
        "max" in content,
        "ecart" in content or "stdev" in content,
    ]

    label_count = sum(stat_labels)

    # Also check for formatting patterns (f-strings or .format())
    has_formatting = bool(re.search(r'f["\']|\.format\s*\(|%\s*[sdf]', content))

    assert label_count >= 2 and has_formatting, (
        f"\n\n"
        f"Expected: Formatted output with statistical labels (at least 2)\n"
        f"Actual: labels found={label_count}, formatting={'found' if has_formatting else 'MISSING'}\n\n"
        f"Suggestion: Format your output:\n"
        f"  print(f'=== {{feed_key}} ===')\n"
        f"  print(f'  Moyenne: {{mean(values):.2f}}')\n"
        f"  print(f'  Min: {{min(values):.2f}}')\n"
        f"  print(f'  Max: {{max(values):.2f}}')\n"
    )
