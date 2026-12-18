"""Anthropic Claude API client using only the Python standard library."""

import json
import os
import urllib.error
import urllib.request


def generate_text(prompt, system=None):
    """Send a prompt to the Anthropic Claude API and return the generated text.

    The API key is read from the ANTHROPIC_API_KEY environment variable and the
    model is read from the ANTHROPIC_MODEL environment variable. Both must be
    set; a clear RuntimeError is raised if either is missing. No model name is
    hardcoded, so the client never depends on a potentially stale default.
    """
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise RuntimeError(
            "ANTHROPIC_API_KEY environment variable is not set. "
            "Set it to your Anthropic API key to use AI-powered planning."
        )

    model = os.environ.get("ANTHROPIC_MODEL")
    if not model:
        raise RuntimeError(
            "ANTHROPIC_MODEL environment variable is not set. "
            "Set it to the Anthropic model you want to use (for example, "
            "claude-sonnet-4-5). See the README for details."
        )

    url = "https://api.anthropic.com/v1/messages"

    messages = [{"role": "user", "content": prompt}]

    payload = {
        "model": model,
        "max_tokens": 2500,
        "messages": messages,
    }
    if system:
        payload["system"] = system

    headers = {
        "x-api-key": api_key,
        "anthropic-version": "2023-06-01",
        "content-type": "application/json",
    }

    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers=headers, method="POST")

    try:
        with urllib.request.urlopen(req) as response:
            body = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        error_body = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(
            f"Anthropic API returned HTTP {exc.code}: {error_body}"
        ) from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(
            f"Failed to connect to Anthropic API: {exc.reason}"
        ) from exc

    content = body.get("content", [])
    return "".join(
        block.get("text", "") for block in content if block.get("type") == "text"
    )
