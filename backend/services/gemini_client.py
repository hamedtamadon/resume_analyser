import os

import google.generativeai as genai

DEFAULT_MODEL = "gemini-3.5-flash-lite"
PING_PROMPT = "Reply with a short, friendly one-sentence greeting confirming you are reachable."


class GeminiError(Exception):
    """Raised when the Gemini API call fails or is misconfigured."""


def get_model_name() -> str:
    return os.getenv("GEMINI_MODEL", DEFAULT_MODEL)


def _configure() -> None:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise GeminiError("GEMINI_API_KEY is not set. Add it to backend/.env.")
    genai.configure(api_key=api_key)


def generate(prompt: str) -> str:
    _configure()
    try:
        model = genai.GenerativeModel(get_model_name())
        result = model.generate_content(prompt)
        text = result.text
    except Exception as exc:  # SDK raises a variety of exception types
        raise GeminiError(f"Gemini API call failed: {exc}") from exc
    if not text:
        raise GeminiError("Gemini API returned an empty response.")
    return text.strip()


def ping() -> tuple[str, str]:
    """Send a hardcoded smoke-test prompt. Returns (prompt, response)."""
    return PING_PROMPT, generate(PING_PROMPT)
