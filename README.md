# Teams webhook and Power Automate validation

This utility checks whether a Teams integration is working in two common scenarios:

- It can send a small Adaptive Card to a Teams incoming webhook URL.
- It can fetch the latest post from a Power Automate HTTP GET URL and print the message content.

No Microsoft Entra client ID, tenant ID, or Microsoft Graph permissions are required.

## What it does

- `read_latest_post()` calls a configured Power Automate GET endpoint and returns the JSON payload.
- `send_test_message()` posts a simple Adaptive Card payload with the text `success` to a Teams webhook.
- `main()` prefers the GET URL when `TEAMS_GET_LAST_POSTS` is configured; otherwise it tries the webhook flow.

## Setup

Create a `.env` file in the project root or set environment variables in your shell:

```env
TEAMS_GET_LAST_POSTS=https://example.com/flow/latest-post
WEBKOOK_TEAMS_URL=https://example.webhook.office.com/webhookb2/...
```

Supported webhook variable names are:

- `WEBKOOK_TEAMS_URL`
- `TEAMS_WEBHOOK_URL`
- `WEBHOOK_TEAMS_URL`

Supported GET URL variable names are:

- `TEAMS_GET_LAST_POSTS`
- `TEAMS_GET_URL`

Run the script:

```powershell
python teams_latest.py
```

If a GET URL is defined, the script fetches and prints the latest message. If no GET URL is defined but a webhook URL is present, it sends a sample `success` Adaptive Card. If neither is configured, the script exits with an error.

## Planned future enhancement

A future version of this project may add an AI/LLM workflow that reads incoming message content, extracts relevant keywords, accesses retrieval-augmented data sources (RAGs), and generates SQL queries based on the identified keywords and post the created query back on Teams channel as a comment to the post.

This enhancement is intended for later implementation and is not part of the current webhook and Power Automate validation functionality.

## Tests

```powershell
python -m unittest discover -s tests
```
