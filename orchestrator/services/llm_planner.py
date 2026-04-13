import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")


def get_plan(query):
    url = "https://api.groq.com/openai/v1/chat/completions"

    prompt = f"""
You are a strict task planner.

Convert the user query into structured steps.

TOOLS:
- math (for calculations like 10*5)
- weather (for city weather like Kathmandu)
- knowledge (for factual questions)

RULES:
- Return ONLY valid JSON
- No explanation
- No markdown
- Always return "steps"

FORMAT:
{{
  "steps": [
    {{"tool": "math", "input": "10*5"}},
    {{"tool": "weather", "input": "Kathmandu"}}
  ]
}}

User query: {query}
"""

    try:
        response = requests.post(
            url,
            headers={
                "Authorization": f"Bearer {GROQ_API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": "llama-3.1-8b-instant",
                "messages": [
                    {
                        "role": "system",
                        "content": "Return ONLY valid JSON. No explanation."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                "temperature": 0,
                "response_format": {"type": "json_object"}
            },
            timeout=30
        )

        data = response.json()

        # DEBUG (safe to keep)
        print("GROQ RESPONSE:", data)

        # API ERROR CHECK
        if "choices" not in data:
            return {
                "steps": [],
                "error": data
            }

        content = data["choices"][0]["message"]["content"]

        print("MODEL OUTPUT:", content)

        # JSON PARSE SAFETY
        try:
            parsed = json.loads(content)
        except json.JSONDecodeError:
            return {
                "steps": [],
                "error": "Invalid JSON from LLM",
                "raw": content
            }

        # VALIDATION
        if "steps" not in parsed:
            return {
                "steps": [],
                "error": "Missing steps in output",
                "raw": parsed
            }

        return parsed

    except requests.exceptions.RequestException as e:
        return {
            "steps": [],
            "error": "Request failed",
            "details": str(e)
        }

    except Exception as e:
        return {
            "steps": [],
            "error": str(e)
        }