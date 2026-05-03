"""
rag_engine.py — NutriChef RAG Engine
Two-stage retrieval: FAISS semantic search → ingredient overlap re-ranking
"""

import numpy as np
import faiss
import requests
from sentence_transformers import SentenceTransformer

OPENROUTER_API_URL = "https://openrouter.ai/api/v1/chat/completions"
EMBED_MODEL        = "all-MiniLM-L6-v2"
LLM_MODEL          = "openrouter/free"
TOP_K              = 3
FAISS_CANDIDATES   = 20


class NutriChefRAG:
    def __init__(self, api_key: str):
        self.api_key  = api_key.strip()
        self.embedder = SentenceTransformer(EMBED_MODEL)
        self.index    = None
        self.recipes  = []
        self.chunks   = []

    def ingest(self, recipes: list):
        self.recipes = recipes
        self.chunks  = [r["content"] for r in recipes]
        embeddings   = self.embedder.encode(
            self.chunks, convert_to_numpy=True, show_progress_bar=False
        ).astype("float32")
        self.index = faiss.IndexFlatL2(embeddings.shape[1])
        self.index.add(embeddings)
        return len(self.recipes)

    def _match(self, user_ingredients: list, recipe: dict) -> tuple:
        """
        Returns (score 0-1, matched_list, missing_list).
        Only allows exact matches or simple singular/plural.
        'onion' does NOT match 'spring onion'.
        """
        user_set   = set(i.lower().strip() for i in user_ingredients)
        recipe_set = set(i.lower().strip() for i in recipe["ingredients"])

        exact = user_set & recipe_set
        partial = set()
        for u in user_set:
            for ri in recipe_set:
                # Only single-word singular/plural (egg↔eggs, tomato↔tomatoes)
                if len(u.split()) == 1 and len(ri.split()) == 1:
                    if u.rstrip('s') == ri.rstrip('s') and u not in exact:
                        partial.add(ri)

        matched = exact | partial
        missing = recipe_set - matched

        if not recipe_set:
            return 0.0, [], []

        ratio = len(matched) / len(recipe_set)
        # Bonus if user covers more than half
        if ratio >= 0.5:
            ratio = min(1.0, ratio * 1.2)

        return ratio, sorted(matched), sorted(missing)

    def _time_ok(self, time_limit: int, recipe: dict) -> bool:
        return recipe["time_minutes"] <= time_limit + 5

    def retrieve(self, query: str, user_ingredients: list,
                 time_limit: int, top_k: int = TOP_K) -> list:
        if self.index is None:
            return []

        # Stage 1 — FAISS top candidates
        k     = min(FAISS_CANDIDATES, len(self.recipes))
        q_vec = self.embedder.encode([query], convert_to_numpy=True).astype("float32")
        distances, indices = self.index.search(q_vec, k)

        candidates = []
        for dist, idx in zip(distances[0], indices[0]):
            if idx < len(self.recipes):
                recipe = self.recipes[idx].copy()
                recipe["_faiss_dist"] = float(dist)
                candidates.append(recipe)

        # Stage 2 — score each by ingredient match + time
        for r in candidates:
            ing_score, matched, missing = self._match(user_ingredients, r)
            time_ok   = self._time_ok(time_limit, r)
            r["_ing_score"] = ing_score
            r["_matched"]   = matched
            r["_missing"]   = missing
            r["_time_ok"]   = time_ok
            # Combined: ingredient match (80%) + time fit (20%)
            r["_score"] = (ing_score * 0.80) + (0.20 if time_ok else 0.0)

        candidates.sort(key=lambda r: r["_score"], reverse=True)

        # Only show recipes where user has at least 30% of ingredients
        strict = [r for r in candidates if r["_ing_score"] >= 0.30]

        # Fallback: if nothing passes strict filter (very unusual ingredients),
        # return top 3 by score so UI never shows empty
        final = strict if strict else candidates

        return final[:top_k]

    def build_query(self, ingredients: list, time_limit: int, goal: str, extra: str) -> str:
        ing_str = ", ".join(ingredients)
        parts   = [f"Recipe using: {ing_str}.",
                   f"Ready in {time_limit} minutes.", f"Goal: {goal}."]
        if extra:
            parts.append(extra)
        return " ".join(parts)

    def generate(self, ingredients: list, time_limit: int,
                 goal: str, extra: str = "") -> dict:
        query     = self.build_query(ingredients, time_limit, goal, extra)
        retrieved = self.retrieve(query, ingredients, time_limit, top_k=TOP_K)

        if not retrieved:
            return {"ai_response": "No recipes found.", "recipes": [], "query": query}

        context = "\n\n---\n\n".join(r["content"] for r in retrieved)
        ing_str = ", ".join(ingredients)

        prompt = f"""You are NutriChef, a smart and friendly Indian cooking assistant.

The user has EXACTLY these ingredients: {ing_str}
Time available: {time_limit} minutes
Goal: {goal}
Extra preferences: {extra if extra else 'None'}

RULES:
- Only recommend recipes from the knowledge base below
- Only recommend if the user has most of the key ingredients
- If a key ingredient is missing, say so clearly and suggest a substitute
- Never invent recipes or ingredients outside the knowledge base
- Be warm, specific and honest

For each recipe:
1. List which user ingredients it uses
2. Mention missing ingredients honestly (max 2-3)
3. Give a health tip matching their goal

RECIPE KNOWLEDGE BASE:
{context}"""

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type":  "application/json",
            "HTTP-Referer":  "https://nutrichef-ai.local",
            "X-Title":       "NutriChef AI",
        }
        body = {
            "model":      LLM_MODEL,
            "messages":   [{"role": "user", "content": prompt}],
            "max_tokens": 800,
        }

        try:
            resp = requests.post(OPENROUTER_API_URL, headers=headers,
                                 json=body, timeout=30)
            resp.raise_for_status()
            ai_response = resp.json()["choices"][0]["message"]["content"].strip()
        except requests.exceptions.HTTPError:
            err = resp.json().get("error", {}).get("message", resp.text)
            if resp.status_code == 401:
                ai_response = "Authentication failed. Please check your API key."
            else:
                ai_response = f"API Error {resp.status_code}: {err}"
        except Exception as e:
            ai_response = f"Request failed: {str(e)}"

        return {"ai_response": ai_response, "recipes": retrieved, "query": query}
