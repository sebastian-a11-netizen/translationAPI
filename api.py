
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from ollama_translator import translate

app = FastAPI(title="TranslateGemma 4B Translation API")


class TranslationRequest(BaseModel):
    text: str
    source_language: str
    target_language: str


@app.get("/")
def home():
    return {
        "message": "TranslateGemma 4B Translation API is running successfully."
    }


@app.post("/translate")
def translate_text(request: TranslationRequest):
    text = request.text.strip()

    if not text:
        raise HTTPException(
            status_code=400,
            detail="El texto no puede estar vacío."
        )

    try:
        result = translate(
            text,
            request.source_language,
            request.target_language
        )

        return {
            "original": text,
            "translation": result,
            "source_language": request.source_language,
            "target_language": request.target_language
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Error interno durante la traducción."
        )
