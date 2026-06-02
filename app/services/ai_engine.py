import openai
from app.config.settings import OPENAI_API_KEY, OPENAI_MODEL
from app.services.prompt_builder import build_prompt
from app.utils.formatter import format_explanation

openai.api_key = OPENAI_API_KEY


def explain_code(code: str, language: str = 'auto') -> str:
    prompt = build_prompt(code, language)
    response = openai.ChatCompletion.create(
        model=OPENAI_MODEL,
        messages=[
            {'role': 'system', 'content': 'You are a developer assistant that explains code clearly and concisely.'},
            {'role': 'user', 'content': prompt},
        ],
        max_tokens=900,
        temperature=0.2,
    )

    explanation = response.choices[0].message.content
    return format_explanation(explanation)
