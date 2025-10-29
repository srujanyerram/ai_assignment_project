
# Recipe Chatbot (Local LLM Placeholder) - FastAPI

This is a small demo that acts as a *placeholder* for a local LLM-backed recipe chatbot.
Instead of a heavy LLM, it uses a simple rule-based + overlap-matching approach so the project
is runnable locally without downloading large models.

## Requirements
- Python 3.8+
- pip install -r requirements.txt

## Install
```bash
cd recipe_chatbot
python3 -m venv .venv
source .venv/bin/activate   # on Windows: .venv\Scripts\activate
pip install -r ../requirements.txt
```

## Run
```bash
cd recipe_chatbot
uvicorn app:app --reload --port 8000
```

## API
POST http://127.0.0.1:8000/get_recipe
Body:
{
  "ingredients": ["egg", "onion"]
}

Response:
{
  "best_match": { "title": "...", "ingredients": [...], "steps": [...] },
  "top_matches": [ ... ]
}

## How to replace with a Local LLM
- The code is organized so `match_recipe` can be replaced with a function that queries a local model.
- Examples:
  - Use HuggingFace `transformers` with an offline model.
  - Run a local server for LlamaCpp / Alpaca and call it from `match_recipe`.
- Keep the same JSON response format when integrating an LLM.

