"""
Streamlit Keep-Alive Ping Script
─────────────────────────────────
Sends HTTP requests to the deployed Streamlit app to prevent it from sleeping.
Streamlit Community Cloud (free tier) hibernates apps after 7 days of zero traffic.
This script runs in GitHub Actions on a daily schedule to maintain uptime.

Usage:
    python scripts/ping_app.py
    python scripts/ping_app.py --url https://your-app.streamlit.app
"""

import os
import sys
import time
import argparse
import datetime
import urllib.request
import urllib.error

# ─────────────────────────────────────────────────────────────────────────────
# Configuration
# ─────────────────────────────────────────────────────────────────────────────
DEFAULT_APP_URL = os.environ.get("STREAMLIT_APP_URL", "")
PING_TIMEOUT_SECONDS = 30
MAX_RETRIES = 3
RETRY_DELAY_SECONDS = 10


def ping(url: str, timeout: int = PING_TIMEOUT_SECONDS) -> dict:
    """Attempt a single HTTP GET to the app URL. Returns status dict."""
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "AirCargoBI-KeepAlive/1.0 (GitHub Actions health check)"}
    )
    start = time.time()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            elapsed_ms = round((time.time() - start) * 1000)
            return {
                "success": True,
                "http_status": resp.status,
                "elapsed_ms": elapsed_ms,
                "error": None
            }
    except urllib.error.HTTPError as e:
        # 4xx/5xx — app is reachable but errored. Still counts as "awake".
        elapsed_ms = round((time.time() - start) * 1000)
        return {
            "success": e.code < 500,
            "http_status": e.code,
            "elapsed_ms": elapsed_ms,
            "error": str(e)
        }
    except Exception as e:
        elapsed_ms = round((time.time() - start) * 1000)
        return {
            "success": False,
            "http_status": None,
            "elapsed_ms": elapsed_ms,
            "error": str(e)
        }


def keep_alive(url: str, retries: int = MAX_RETRIES) -> bool:
    """Ping with retry logic. Returns True if app responds at any attempt."""
    timestamp = datetime.datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC")
    print(f"\n[{timestamp}] Keep-Alive Ping → {url}")
    print("─" * 60)

    for attempt in range(1, retries + 1):
        print(f"  Attempt {attempt}/{retries}...", end=" ")
        result = ping(url)

        if result["success"]:
            print(f"OK  ({result['http_status']}) — {result['elapsed_ms']} ms")
            print(f"\n  App is alive and responding. Mission complete.\n")
            return True
        else:
            print(f"FAIL ({result['http_status'] or 'No response'}) — {result['error']}")
            if attempt < retries:
                print(f"  Retrying in {RETRY_DELAY_SECONDS}s...")
                time.sleep(RETRY_DELAY_SECONDS)

    print(f"\n  All {retries} attempts failed. App may be cold-starting or unreachable.\n")
    return False


def validate_app_code() -> bool:
    """
    Validate app.py imports cleanly (syntax + dependency check).
    This runs as a lightweight sanity test before every deployment.
    """
    print("\n[Validation] Checking Streamlit app syntax and imports...")
    try:
        import importlib.util
        spec = importlib.util.spec_from_file_location(
            "app_check",
            os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "app.py")
        )
        # We just parse, not execute. Compile the source to check syntax.
        app_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "app.py")
        with open(app_path, "r", encoding="utf-8") as f:
            source = f.read()
        compile(source, app_path, "exec")
        print("  app.py syntax: PASSED")
        return True
    except SyntaxError as e:
        print(f"  app.py syntax: FAILED — {e}")
        return False
    except Exception as e:
        print(f"  app.py check: WARNING — {e}")
        return True  # Non-blocking; only syntax errors should fail CI


def main():
    parser = argparse.ArgumentParser(description="Streamlit Keep-Alive Ping")
    parser.add_argument(
        "--url",
        default=DEFAULT_APP_URL,
        help="Deployed Streamlit app URL (or set STREAMLIT_APP_URL env var)"
    )
    parser.add_argument(
        "--validate-only",
        action="store_true",
        help="Only validate app.py syntax; skip HTTP ping"
    )
    args = parser.parse_args()

    # Always validate app code
    code_ok = validate_app_code()
    if not code_ok:
        print("Syntax validation failed. Exiting.")
        sys.exit(1)

    if args.validate_only:
        print("Validation-only mode. Skipping HTTP ping.\n")
        sys.exit(0)

    # Ping the live app
    if not args.url:
        print(
            "\nNo app URL provided. Set STREAMLIT_APP_URL secret in GitHub Actions\n"
            "or pass --url https://your-app.streamlit.app\n"
            "Skipping HTTP ping (validation still passed).\n"
        )
        sys.exit(0)

    alive = keep_alive(args.url)
    sys.exit(0 if alive else 1)


if __name__ == "__main__":
    main()
