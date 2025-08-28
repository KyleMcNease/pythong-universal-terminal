
from __future__ import annotations
from typing import Optional

class LLMAdapter:
    """
    Placeholder adapter: returns None by default.
    Integrate your preferred provider here (OpenAI/Anthropic/Groq/etc.).
    Enforce a strict schema: { "command": "...", "why": "..." }.
    """
    def __init__(self, provider: str | None = None):
        self.provider = provider

    def suggest(self, prompt: str) -> Optional[dict]:
        # TODO: wire an actual provider; keep suggest-only semantics.
        return None
