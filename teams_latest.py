import os
from pathlib import Path

import requests
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent / ".env")


def _first_env(*names: str) -> str:
    for name in names:
        value = os.getenv(name, "").strip()
        if value:
            return value
    return ""


def read_latest_post(get_url: str | None = None) -> dict | None:
    url = (get_url or _first_env("TEAMS_GET_LAST_POSTS")).strip()
    if not url:
        raise ValueError("Set TEAMS_GET_LAST_POSTS to a valid Power Automate GET URL.")

    response = requests.get(url, timeout=30)
    if response.status_code != 200:
        print("Error:", response.status_code, response.text)
        return None

    try:
        latest_post = response.json()
    except ValueError as exc:
        raise ValueError("The GET response was not valid JSON.") from exc

    print("Message:", latest_post.get("content"))
    
    return latest_post


def send_test_message(webhook_url: str | None = None) -> requests.Response:
    url = (webhook_url or _first_env("WEBKOOK_TEAMS_URL", "TEAMS_WEBHOOK_URL", "WEBHOOK_TEAMS_URL")).strip()
    if not url or "YOUR_" in url.upper():
        raise ValueError("Set WEBKOOK_TEAMS_URL or TEAMS_WEBHOOK_URL to a valid Teams incoming webhook URL.")

    payload = {

                "contentType": "application/vnd.microsoft.card.adaptive",
                "content": {
                    "$schema": "http://adaptivecards.io/schemas/adaptive-card.json",
                    "type": "AdaptiveCard",
                    "version": "1.4",
                    "body": [{"type": "TextBlock", "text": "success"}],
                },
            
    }

    response = requests.post(url, json=payload, timeout=30)
    print(response.status_code, response.text)
    return response


def main() -> int:
    try:
        if _first_env("TEAMS_GET_LAST_POSTS", "TEAMS_GET_URL"):
            read_latest_post()
            return 0
        # if _first_env("WEBKOOK_TEAMS_URL", "TEAMS_WEBHOOK_URL", "WEBHOOK_TEAMS_URL"):
        #     send_test_message()
        #     return 0
        raise ValueError("Set TEAMS_GET_LAST_POSTS or WEBKOOK_TEAMS_URL in the .env file.")
    except ValueError as exc:
        print(exc, flush=True)
        return 1
    except requests.RequestException as exc:
        print(f"Connection failed: {exc}", flush=True)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
