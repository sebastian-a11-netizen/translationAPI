
import requests

OLLAMA_URL = "http://127.0.0.1:11434/api/chat"
MODEL = "translategemma:4b"

LANGUAGES = {
    "es": ("Spanish", "es"),
    "en": ("English", "en"),
    "fr": ("French", "fr"),
    "de": ("German", "de"),
    "it": ("Italian", "it"),
    "pt": ("Portuguese", "pt"),
    "zh": ("Chinese (Simplified)", "zh-Hans"),
    "ja": ("Japanese", "ja"),
    "ko": ("Korean", "ko"),
    "ar": ("Arabic", "ar"),
    "ru": ("Russian", "ru"),
}

def translate(text: str, source_language: str, target_language: str) -> str:
    text = text.strip()

    if not text:
        raise ValueError("El texto no puede estar vacío.")

    if source_language not in LANGUAGES:
        raise ValueError(f"Idioma de origen no compatible: {source_language}")

    if target_language not in LANGUAGES:
        raise ValueError(f"Idioma de destino no compatible: {target_language}")

    if source_language == target_language:
        raise ValueError("Los idiomas deben ser diferentes.")

    source_name, source_code = LANGUAGES[source_language]
    target_name, target_code = LANGUAGES[target_language]

    prompt = f"""You are a professional {source_name} ({source_code}) to {target_name} ({target_code}) translator. Your goal is to accurately convey the meaning and nuances of the original {source_name} text while adhering to {target_name} grammar, vocabulary, and cultural sensitivities.
Produce only the {target_name} translation, without any additional explanations or commentary. Please translate the following {source_name} text into {target_name}:


{text}
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "messages": [
                {"role": "user", "content": prompt}
            ],
            "stream": False,
            "options": {
                "temperature": 0
            }
        },
        timeout=(10, 300),
    )

    response.raise_for_status()

    return response.json()["message"]["content"].strip()
