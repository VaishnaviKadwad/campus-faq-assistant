"""Answer generation: real LLM if configured, otherwise a clearly labelled MOCK mode."""
import os
import re

import requests

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

from prompt_engineering import SYSTEM_PROMPT, build_user_prompt


def llm_configured():
    return all(os.getenv(k) for k in ("LLM_API_URL", "LLM_API_KEY", "LLM_MODEL"))


def _numbers(text):
    return set(re.findall(r"\d+(?::\d+)?", text))


def generate_answer(question, faq):
    """Return (answer_text, mode). mode is 'LLM' or 'MOCK'."""
    approved = faq["answer"]
    if llm_configured():
        try:
            resp = requests.post(
                os.getenv("LLM_API_URL"),
                headers={"Authorization": f"Bearer {os.getenv('LLM_API_KEY')}"},
                json={
                    "model": os.getenv("LLM_MODEL"),
                    "temperature": 0.2,
                    "max_tokens": 200,
                    "messages": [
                        {"role": "system", "content": SYSTEM_PROMPT},
                        {"role": "user", "content": build_user_prompt(question, faq)},
                    ],
                },
                timeout=20,
            )
            resp.raise_for_status()
            text = resp.json()["choices"][0]["message"]["content"].strip()
            # Guardrail: reject replies that introduce numbers not in the approved answer.
            if text and _numbers(text) <= _numbers(approved):
                return text, "LLM"
        except Exception:
            pass  # fall back to mock
    return f"Here's what I found under {faq['category']}: {approved}", "MOCK"
