# TranslateGemma 4B Translation API

A lightweight translation API built with FastAPI and powered by Google TranslateGemma 4B through Ollama.

## Features

- Translation powered by TranslateGemma 4B.
- 11 supported languages.
- FastAPI REST API.
- Local inference through Ollama.
- Simple JSON request and response format.

## Supported Languages

| Code | Language |
|---|---|
| es | Spanish |
| en | English |
| fr | French |
| de | German |
| it | Italian |
| pt | Portuguese |
| zh | Chinese (Simplified) |
| ja | Japanese |
| ko | Korean |
| ar | Arabic |
| ru | Russian |

## Requirements

- Python 3.12 or newer
- Ollama
- TranslateGemma 4B model

## Installation

Clone the repository:

```bash
git clone https://github.com/sebastian-a11-netizen/translationAPI.git
cd translationAPI
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Ollama Setup

Install Ollama, then download TranslateGemma 4B:

```bash
ollama pull translategemma:4b
```

Make sure the Ollama service is running before starting the API.

## Run the API

```bash
uvicorn api:app --host 127.0.0.1 --port 8000
```

Interactive API documentation:

http://127.0.0.1:8000/docs

## API Usage

### POST /translate

Request body:

```json
{
  "text": "Hola, ¿cómo estás?",
  "source_language": "es",
  "target_language": "en"
}
```

Response:

```json
{
  "original": "Hola, ¿cómo estás?",
  "translation": "Hello, how are you?",
  "source_language": "es",
  "target_language": "en"
}
```

## License

No license has been specified yet.
