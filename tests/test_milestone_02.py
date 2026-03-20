"""
Milestone 2: REST Operations (35 points)
=========================================

This milestone verifies that the student has:
1. Used correct Adafruit IO API v2 URL pattern
2. Used X-AIO-Key header authentication
3. Made GET requests
4. Made POST requests
5. Parsed JSON responses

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
# Test 2.1: Adafruit IO URL Pattern (7 points)
# ---------------------------------------------------------------------------
def test_adafruit_io_url():
    """
    Verify correct Adafruit IO API v2 URL pattern.

    Expected: 'io.adafruit.com/api/v2' in code

    Suggestion: Use the v2 API base URL:
        BASE_URL = f'https://io.adafruit.com/api/v2/{AIO_USERNAME}'
    """
    script_path = REPO_ROOT / "rest_client.py"

    if not script_path.exists():
        pytest.skip("rest_client.py not found")

    content = script_path.read_text()

    has_url = re.search(r'io\.adafruit\.com/api/v2', content)

    assert has_url, (
        f"\n\n"
        f"Expected: Adafruit IO API v2 URL pattern\n"
        f"Actual: URL pattern 'io.adafruit.com/api/v2' not found\n\n"
        f"Suggestion: Use the v2 API base URL:\n"
        f"  BASE_URL = f'https://io.adafruit.com/api/v2/{{AIO_USERNAME}}'\n"
        f"\n"
        f"The v2 API is the current version of Adafruit IO REST API.\n"
    )


# ---------------------------------------------------------------------------
# Test 2.2: Header Authentication (7 points)
# ---------------------------------------------------------------------------
def test_header_authentication():
    """
    Verify X-AIO-Key header authentication is used.

    Expected: 'X-AIO-Key' string in code

    WHY THIS MATTERS:
    Header authentication is more secure than query parameter auth.
    The key is not visible in URLs, browser history, or server logs.

    Suggestion: Use header authentication:
        headers = {'X-AIO-Key': AIO_KEY}
        response = requests.get(url, headers=headers)
    """
    script_path = REPO_ROOT / "rest_client.py"

    if not script_path.exists():
        pytest.skip("rest_client.py not found")

    content = script_path.read_text()

    has_header_auth = re.search(r'X-AIO-Key', content)

    assert has_header_auth, (
        f"\n\n"
        f"Expected: X-AIO-Key header for authentication\n"
        f"Actual: X-AIO-Key header not found\n\n"
        f"WHY THIS MATTERS:\n"
        f"  Header auth is more secure than query parameter auth.\n"
        f"  The key is hidden from URLs, browser history, and server logs.\n\n"
        f"Suggestion: Use header authentication:\n"
        f"  HEADERS = {{'X-AIO-Key': AIO_KEY}}\n"
        f"  response = requests.get(url, headers=HEADERS)\n"
    )


# ---------------------------------------------------------------------------
# Test 2.3: GET Request (7 points)
# ---------------------------------------------------------------------------
def test_get_request():
    """
    Verify that a GET request is made.

    Expected: requests.get( call in code

    Suggestion: Make a GET request:
        response = requests.get(f'{BASE_URL}/feeds/temperature', headers=HEADERS)
    """
    script_path = REPO_ROOT / "rest_client.py"

    if not script_path.exists():
        pytest.skip("rest_client.py not found")

    content = script_path.read_text()

    has_get = re.search(r'requests\.get\s*\(', content)

    assert has_get, (
        f"\n\n"
        f"Expected: requests.get() call\n"
        f"Actual: No GET request found\n\n"
        f"Suggestion: Make a GET request to retrieve feed data:\n"
        f"  response = requests.get(\n"
        f"      f'{{BASE_URL}}/feeds/temperature',\n"
        f"      headers=HEADERS\n"
        f"  )\n"
    )


# ---------------------------------------------------------------------------
# Test 2.4: POST Request (7 points)
# ---------------------------------------------------------------------------
def test_post_request():
    """
    Verify that a POST request is made.

    Expected: requests.post( call in code

    Suggestion: Make a POST request:
        response = requests.post(
            f'{BASE_URL}/feeds/temperature/data',
            headers=HEADERS,
            json={'value': 22.5}
        )
    """
    script_path = REPO_ROOT / "rest_client.py"

    if not script_path.exists():
        pytest.skip("rest_client.py not found")

    content = script_path.read_text()

    has_post = re.search(r'requests\.post\s*\(', content)

    assert has_post, (
        f"\n\n"
        f"Expected: requests.post() call\n"
        f"Actual: No POST request found\n\n"
        f"Suggestion: Make a POST request to send data:\n"
        f"  response = requests.post(\n"
        f"      f'{{BASE_URL}}/feeds/temperature/data',\n"
        f"      headers=HEADERS,\n"
        f"      json={{'value': 22.5}}\n"
        f"  )\n"
    )


# ---------------------------------------------------------------------------
# Test 2.5: JSON Parsing (7 points)
# ---------------------------------------------------------------------------
def test_json_parsing():
    """
    Verify that JSON parsing is used on responses.

    Expected: .json() method call or json.loads() usage

    Suggestion: Parse JSON response:
        data = response.json()
        print(f"Value: {data['value']}")
    """
    script_path = REPO_ROOT / "rest_client.py"

    if not script_path.exists():
        pytest.skip("rest_client.py not found")

    content = script_path.read_text()

    has_json = re.search(r'\.json\s*\(\s*\)|json\.loads\s*\(', content)

    assert has_json, (
        f"\n\n"
        f"Expected: JSON parsing (.json() or json.loads())\n"
        f"Actual: No JSON parsing found\n\n"
        f"Suggestion: Parse the JSON response:\n"
        f"  data = response.json()\n"
        f"  print(f\"Value: {{data['value']}}\")\n"
        f"\n"
        f"The .json() method converts the HTTP response body to a Python dict.\n"
    )
