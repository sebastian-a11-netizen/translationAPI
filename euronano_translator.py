
from pathlib import Path
from threading import Lock

from qvac_nmt import load_model


BASE_DIR = Path(__file__).resolve().parent
MODELS_DIR = BASE_DIR / "models"

# Cargar ambos modelos una sola vez.
en_to_xx = load_model(
    MODELS_DIR / "en-xx" / "Base" / "fp32"
)

xx_to_en = load_model(
    MODELS_DIR / "xx-en" / "Base" / "fp32"
)

# Evitar ejecuciones simultáneas sobre los mismos modelos.
_model_lock = Lock()


def translate(
    text: str,
    source_language: str,
    target_language: str,
) -> str:
    text = text.strip()

    if not text:
        raise ValueError("El texto no puede estar vacío.")

    if source_language == "en" and target_language == "es":
        model = en_to_xx
        text = f"##ES {text}"

    elif source_language == "es" and target_language == "en":
        model = xx_to_en

    else:
        raise ValueError(
            "Combinación de idiomas no compatible. "
            "Idiomas disponibles: en-es y es-en."
        )

    with _model_lock:
        return model.translate(text)
