"""
Milestone 1: Script Setup (25 points)
======================================

This milestone verifies that the student has:
1. Created a valid rest_client.py script
2. Included PEP 723 inline metadata
3. Imported the requests library
4. Configured credentials via environment variables
5. No hardcoded API keys

These tests analyze code structure.
SECURITY: We verify no API keys are committed.
"""

import ast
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
# Test 1.1: Script Exists (5 points)
# ---------------------------------------------------------------------------
def test_script_exists():
    """
    Verify that rest_client.py exists in the repository.

    Expected: rest_client.py file present

    Suggestion: Create rest_client.py with your REST API code.
    """
    script_path = REPO_ROOT / "rest_client.py"

    assert script_path.exists(), (
        f"\n\n"
        f"Expected: rest_client.py file in repository root\n"
        f"Actual: File not found at {script_path}\n\n"
        f"Suggestion: Create rest_client.py with your Adafruit IO REST code.\n"
    )


# ---------------------------------------------------------------------------
# Test 1.2: PEP 723 Metadata (5 points)
# ---------------------------------------------------------------------------
def test_pep723_metadata():
    """
    Verify that rest_client.py contains PEP 723 inline script metadata.

    Expected: '# /// script' block with 'requests' dependency

    Suggestion: Add at the top of your script:
        # /// script
        # requires-python = ">=3.9"
        # dependencies = ["requests"]
        # ///
    """
    script_path = REPO_ROOT / "rest_client.py"

    if not script_path.exists():
        pytest.skip("rest_client.py not found")

    content = script_path.read_text()

    has_script_block = "# /// script" in content
    has_requests_dep = bool(re.search(r'dependencies\s*=\s*\[.*requests.*\]', content))

    assert has_script_block and has_requests_dep, (
        f"\n\n"
        f"Expected: PEP 723 metadata block with requests dependency\n"
        f"Actual: script block={'found' if has_script_block else 'MISSING'}, "
        f"requests dep={'found' if has_requests_dep else 'MISSING'}\n\n"
        f"Suggestion: Add at the top of your script:\n"
        f"  # /// script\n"
        f"  # requires-python = \">=3.9\"\n"
        f"  # dependencies = [\"requests\"]\n"
        f"  # ///\n"
        f"\n"
        f"This allows 'uv run rest_client.py' to install dependencies automatically.\n"
    )


# ---------------------------------------------------------------------------
# Test 1.3: Requests Import (5 points)
# ---------------------------------------------------------------------------
def test_requests_import():
    """
    Verify that the requests library is imported.

    Expected: import requests (or from requests import ...)

    Suggestion: Add: import requests
    """
    script_path = REPO_ROOT / "rest_client.py"

    if not script_path.exists():
        pytest.skip("rest_client.py not found")

    content = script_path.read_text()

    try:
        tree = ast.parse(content)
    except SyntaxError:
        pytest.skip("Syntax error in rest_client.py")

    imports = [
        node for node in ast.walk(tree)
        if isinstance(node, (ast.Import, ast.ImportFrom))
    ]

    has_requests = any(
        (isinstance(n, ast.Import) and any(a.name == "requests" for a in n.names))
        or (isinstance(n, ast.ImportFrom) and n.module and n.module.startswith("requests"))
        for n in imports
    )

    assert has_requests, (
        f"\n\n"
        f"Expected: import requests\n"
        f"Actual: requests library not imported\n\n"
        f"Suggestion: Add at the top of your script:\n"
        f"  import requests\n"
        f"\n"
        f"The requests library is used for all HTTP operations (GET, POST).\n"
    )


# ---------------------------------------------------------------------------
# Test 1.4: Environment Variable Credentials (5 points)
# ---------------------------------------------------------------------------
def test_env_credentials():
    """
    Verify that credentials are configured via environment variables.

    Expected: os.environ.get() or os.getenv() for username and key

    Suggestion: Never hardcode API keys! Use:
        AIO_USERNAME = os.environ.get('ADAFRUIT_IO_USERNAME')
        AIO_KEY = os.environ.get('ADAFRUIT_IO_KEY')
    """
    script_path = REPO_ROOT / "rest_client.py"

    if not script_path.exists():
        pytest.skip("rest_client.py not found")

    content = script_path.read_text()

    has_environ = bool(re.search(r'os\.environ\.get|os\.getenv', content))

    has_username = any([
        "ADAFRUIT_IO_USERNAME" in content,
        "AIO_USERNAME" in content,
    ])

    has_key = any([
        "ADAFRUIT_IO_KEY" in content,
        "AIO_KEY" in content,
    ])

    assert has_environ and has_username and has_key, (
        f"\n\n"
        f"Expected: Credentials via environment variables\n"
        f"Actual: environ={'found' if has_environ else 'MISSING'}, "
        f"username={'found' if has_username else 'MISSING'}, "
        f"key={'found' if has_key else 'MISSING'}\n\n"
        f"Suggestion: Configure credentials safely:\n"
        f"  import os\n"
        f"  AIO_USERNAME = os.environ.get('ADAFRUIT_IO_USERNAME')\n"
        f"  AIO_KEY = os.environ.get('ADAFRUIT_IO_KEY')\n"
        f"\n"
        f"Never hardcode API keys in your code!\n"
    )


# ---------------------------------------------------------------------------
# Test 1.5: SECURITY - No Hardcoded API Keys (5 points)
# ---------------------------------------------------------------------------
def test_no_hardcoded_keys():
    """
    SECURITY: Verify that no API keys are hardcoded in the code.

    Expected: No 'aio_xxxxx' patterns in code

    WHY THIS MATTERS:
    Hardcoded API keys in public repos are a security risk.
    Anyone can use your key and exhaust your quota or access your data.

    Suggestion: Use environment variables:
        AIO_KEY = os.environ.get('ADAFRUIT_IO_KEY')
    """
    script_path = REPO_ROOT / "rest_client.py"

    if not script_path.exists():
        pytest.skip("rest_client.py not found")

    content = script_path.read_text()

    # Adafruit IO keys start with "aio_" followed by alphanumeric characters
    has_hardcoded_key = re.search(r'["\']aio_[a-zA-Z0-9]{20,}["\']', content)

    assert not has_hardcoded_key, (
        f"\n\n"
        f"SECURITY WARNING: Hardcoded API key detected!\n\n"
        f"Expected: No API keys in source code\n"
        f"Actual: Found pattern matching Adafruit IO key\n\n"
        f"WHY THIS MATTERS:\n"
        f"  - Public repos expose your key to everyone\n"
        f"  - Anyone can use your quota or access your data\n"
        f"  - Keys can be revoked, breaking your code\n\n"
        f"Suggestion: Use environment variables:\n"
        f"  AIO_KEY = os.environ.get('ADAFRUIT_IO_KEY')\n"
        f"\n"
        f"Then set the env var before running:\n"
        f"  export ADAFRUIT_IO_KEY='your_key_here'\n"
    )
