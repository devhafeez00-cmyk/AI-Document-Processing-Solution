import os
import openai

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if OPENAI_API_KEY:
    openai.api_key = OPENAI_API_KEY

MODEL_NAME = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")


def complete(prompt: str, temperature: float = 0.0) -> str:
    if not OPENAI_API_KEY:
        return prompt

    response = openai.ChatCompletion.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt}],
        temperature=temperature,
        max_tokens=800,
    )
    return response.choices[0].message.content.strip()
