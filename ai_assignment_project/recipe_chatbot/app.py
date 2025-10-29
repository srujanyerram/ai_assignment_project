
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
import json
import os
from difflib import SequenceMatcher
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI(title="Local Recipe Chatbot (placeholder LLM)")

DATA_FILE = os.path.join(os.path.dirname(__file__), "recipes.json")

def similarity(a: str, b: str) -> float:
    return SequenceMatcher(None, a.lower(), b.lower()).ratio()

class IngredientsRequest(BaseModel):
    ingredients: List[str]

@app.on_event("startup")
def load_data():
    global RECIPES
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        RECIPES = json.load(f)

def match_recipe(ingredients: List[str]):
    # Simple matching: score recipes by how many ingredients overlap (case-insensitive)
    query = set([i.lower().strip() for i in ingredients])
    scored = []
    for r in RECIPES:
        ing = set([x.lower().strip() for x in r["ingredients"]])
        overlap = len(query & ing)
        # secondary: title similarity with joined query
        title_sim = similarity(" ".join(ingredients), r["title"])
        score = overlap + 0.1 * title_sim
        scored.append((score, r))
    scored.sort(key=lambda x: x[0], reverse=True)
    best = scored[0][1] if scored else None
    return best, scored[:5]

@app.post("/get_recipe")
def get_recipe(req: IngredientsRequest):
    best, top = match_recipe(req.ingredients)
    if not best:
        return {"error": "No recipes found."}
    return {"best_match": best, "top_matches": [r for (_, r) in top]}

@app.get("/", response_class=HTMLResponse)
def serve_index():
    with open("index.html", "r", encoding="utf-8") as f:
        return f.read()
def root():
    return {"message": "Local Recipe Chatbot API - POST /get_recipe with JSON {ingredients: [...]}"}
