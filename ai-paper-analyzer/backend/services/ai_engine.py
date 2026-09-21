"""
AI analysis service.
Wraps calls to the Anthropic API for summarization, key-point extraction,
methodology breakdown, keyword extraction, and Q&A over a paper's text.

Swap `anthropic` for any other LLM SDK if you prefer a different provider.
"""
import os
import json
from anthropic import Anthropic

client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
MODEL = "claude-3-5-sonnet-20240620"

# Keep prompts within a safe context budget for very long papers.
MAX_CHARS = 60000


def _truncate(text: str) -> str:
    return text[:MAX_CHARS]


def analyze_paper(full_text: str) -> dict:
    """
    Runs a single structured-output call that returns summary, key points,
    methodology, and keywords as JSON.
    """
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key or api_key == "your_api_key_here":
        # Provide a mock response if no real API key is configured
        import asyncio
        return {
            "summary": "[MOCK] This is a simulated summary because no Anthropic API key was provided.",
            "key_points": json.dumps(["[MOCK] Key point 1", "[MOCK] Key point 2"]),
            "methodology": "[MOCK] The methodology was simulated.",
            "keywords": json.dumps(["mock", "test", "simulated"]),
        }

    prompt = f"""You are analyzing an academic paper. Read the text below and
respond with ONLY a JSON object (no markdown, no commentary) with these keys:
- "summary": a 3-5 sentence plain-language summary
- "key_points": a list of 4-6 short bullet strings covering the main contributions
- "methodology": 2-4 sentences describing the methods/approach used
- "keywords": a list of 5-10 relevant keyword strings

Paper text:
{_truncate(full_text)}
"""

    response = client.messages.create(
        model=MODEL,
        max_tokens=1500,
        messages=[{"role": "user", "content": prompt}],
    )

    raw = "".join(block.text for block in response.content if block.type == "text")
    cleaned = raw.replace("```json", "").replace("```", "").strip()

    try:
        data = json.loads(cleaned)
    except json.JSONDecodeError:
        # Fall back to storing the raw text if the model didn't return clean JSON
        data = {
            "summary": cleaned,
            "key_points": [],
            "methodology": "",
            "keywords": [],
        }

    return {
        "summary": data.get("summary", ""),
        "key_points": json.dumps(data.get("key_points", [])),
        "methodology": data.get("methodology", ""),
        "keywords": json.dumps(data.get("keywords", [])),
    }


def answer_question(full_text: str, question: str) -> str:
    """Answers a question about the paper using its full text as context."""
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key or api_key == "your_api_key_here":
        return f"[MOCK] Simulated answer to your question: '{question}'"

    prompt = f"""Answer the question below using ONLY the paper text as context.
If the answer isn't in the paper, say so clearly.

Paper text:
{_truncate(full_text)}

Question: {question}
"""

    response = client.messages.create(
        model=MODEL,
        max_tokens=800,
        messages=[{"role": "user", "content": prompt}],
    )

    return "".join(block.text for block in response.content if block.type == "text")
