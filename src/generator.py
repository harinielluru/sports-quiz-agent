import json
from google import genai

from src.config import GEMINI_API_KEY
from src.database import search_sport
from src.search import web_search

client = genai.Client(api_key=GEMINI_API_KEY)


def generate_quiz(sport, difficulty):
    try:
        # Get local context
        db_context = search_sport(sport)

        # Get latest web context
        web_context = web_search(
            f"{sport} latest records championships famous players",
            max_results=3
        )

        context = "\n".join(db_context) + "\n\n" + web_context

        prompt = f"""
You are a sports quiz generator.

Use ONLY the context below.

Generate EXACTLY 5 questions.

Return ONLY valid JSON.

Format:

[
  {{
    "question":"...",
    "options":["A","B","C","D"],
    "answer":"A",
    "explanation":"..."
  }}
]

Sport: {sport}

Difficulty: {difficulty}

Context:
{context}

Return JSON only.
"""

        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt
        )

        text = response.text.strip()

        # Remove markdown if Gemini wraps JSON
        if text.startswith("```json"):
            text = text.replace("```json", "").replace("```", "").strip()

        elif text.startswith("```"):
            text = text.replace("```", "").strip()

        quiz = json.loads(text)

        return quiz

    except Exception as e:
        print(e)
        return []