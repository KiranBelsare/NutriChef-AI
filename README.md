# NutriChef AI - Your Personal Indian Kitchen Assistant

**ALTA School of Technology — AI Builders Fellowship | Final Major Project**

---

## Problem Statement

Every day millions of Indians open their fridge, see a handful of ingredients, and spend 20 minutes wondering what to cook. Most recipe apps show Western food or require ingredients you don't have. There is no intelligent assistant that understands Indian pantry staples, respects your time constraints, and gives nutrition-aware recommendations grounded in real recipe data.

NutriChef AI solves this. Tell it what ingredients you have, how much time you have, and your health goal — and it recommends the best matching Indian recipes with full calorie, protein, fat, and carb breakdowns, powered by Retrieval-Augmented Generation.

---
<img width="1440" height="808" alt="Screenshot 2026-05-03 at 6 26 21 PM" src="https://github.com/user-attachments/assets/513633ab-881f-4f51-a76d-537cfb26eca2" />

## Features

- Input your available ingredients and get accurately matched recipes
- Set your available cooking time from 5 to 60 minutes
- Choose your goal: Healthy, High Protein, Weight Loss, Comfort Food, Quick and Easy
- Full nutrition breakdown: calories, protein, fat, carbohydrates per recipe
- Food images displayed for every recommendation
- Nutrition comparison table and bar chart across recommended recipes
- Ingredient overlap checker: shows what you have vs what you may need
- Two-stage RAG retrieval: FAISS semantic search + ingredient overlap re-ranking
- Answers are grounded in real recipe data — no hallucinated nutrition values
- Search history to track past queries
- 20 Indian and everyday recipes in the knowledge base

---

## Tech Stack

| Component | Technology |
|---|---|
| Language | Python 3.10+ |
| Embeddings | sentence-transformers (all-MiniLM-L6-v2) |
| Vector Database | FAISS (Facebook AI Similarity Search) |
| LLM API | OpenRouter API (openrouter/free) |
| Web UI | Streamlit |
| Data | Pandas |
| Images | Unsplash (hardcoded photo IDs per recipe) |

---

## RAG Architecture

**Ingestion Phase (runs once at startup):**

Recipe documents loaded → Text content extracted → Embedded with MiniLM-L6-v2 → Stored in FAISS IndexFlatL2

**Query Phase (runs on every user request):**

User inputs (ingredients + time + goal) → Natural language query built → Query embedded → FAISS ANN search returns top 20 candidates → Two-stage re-ranking by ingredient overlap score and time fit → Top 3 recipes retrieved → Injected into LLM prompt → OpenRouter generates personalised response

**Why two-stage retrieval?**

Pure FAISS semantic search returns results based on text similarity, not actual ingredient availability. A user who has only onion and tomato could get Egg Fried Rice just because it is semantically related to Indian food. The second stage re-ranks by real ingredient overlap so the system only recommends recipes the user can actually make.

**Why RAG and not just a prompt?**

Without RAG the LLM would hallucinate calorie counts, invent recipes, and give generic responses. With RAG every recommendation is grounded in our verified recipe knowledge base. Nutrition data is always accurate because it comes from the documents, not from model memory.

---

## AI Prompts Used

**Retrieval Query Prompt (used for FAISS embedding):**

```
Recipe using: eggs, onion, tomato, paneer, bread.
Ready in 20 minutes. Goal: High Protein.
```

This natural language query is embedded and used for semantic vector search.

**Generation Prompt (sent to LLM with retrieved context):**

```
You are NutriChef, a smart and friendly Indian cooking assistant.

The user has EXACTLY these ingredients: eggs, onion, tomato, paneer, bread
Time available: 20 minutes
Goal: High Protein
Extra preferences: None

RULES:
- Only recommend recipes from the knowledge base below
- Only recommend if the user has most of the key ingredients
- If a key ingredient is missing, say so clearly and suggest a substitute
- Never invent recipes or ingredients outside the knowledge base

For each recipe:
1. List which user ingredients it uses
2. Mention missing ingredients honestly (max 2-3)
3. Give a health tip matching their goal

[RETRIEVED RECIPE CONTEXT INJECTED HERE]
```

**Why this prompt works:**

- Role assignment sets the persona and tone
- EXACTLY keyword prevents the LLM from assuming extra ingredients
- Strict grounding rules prevent hallucination
- Honest missing ingredient instruction builds user trust
- Goal-aware health tip makes responses personalized

---

## Project Structure

```
nutrichef/
├── app.py            - Streamlit web UI with premium food magazine design
├── rag_engine.py     - RAG pipeline with two-stage retrieval
├── recipes.py        - Knowledge base: 20 recipes with full nutrition data
├── requirements.txt  - All Python dependencies
├── .env              - API key config (never pushed to GitHub)
├── .gitignore        - Excludes .env and pycache
└── README.md         - This file
```

---

## Setup and Run

**Step 1 - Move project out of Downloads (important on Mac)**

```
mv ~/Downloads/nutrichef ~/Desktop/nutrichef
cd ~/Desktop/nutrichef
```

**Step 2 - Create virtual environment**

```
python3 -m venv venv
source venv/bin/activate
```

**Step 3 - Install dependencies**

```
pip install -r requirements.txt
```

**Step 4 - Add your API key**

Open .env and replace the placeholder:

```
OPENROUTER_API_KEY=sk-or-YOUR_KEY_HERE
```

Get a free key at https://openrouter.ai/keys

**Step 5 - Run the app**

```
streamlit run app.py
```

---

## Sample Inputs and Outputs

**Test Case 1 — High Protein Breakfast**

Input: eggs, onion, tomato, paneer | Time: 20 min | Goal: High Protein

Output: Masala Omelette (220 kcal, 14g protein), Paneer Bhurji (320 kcal, 22g protein)

AI notes: Uses all your ingredients. Add a pinch of salt and cumin for better flavour.

---

**Test Case 2 — Quick Smoothie**

Input: banana, milk, oats, peanut butter, honey | Time: 5 min | Goal: Quick and Easy

Output: Banana Oats Protein Smoothie (310 kcal, 12g protein)

AI notes: Perfect match. All ingredients present. Zero cooking required. Ready in 5 minutes.

---

**Test Case 3 — Dal and Rice**

Input: toor dal, rice, onion, tomato, garlic | Time: 30 min | Goal: Healthy and Nutritious

Output: Dal Tadka (280 kcal, 16g protein), Vegetable Khichdi

AI notes: Classic Indian comfort meal. High in plant protein and fibre.

---

**Test Case 4 — Minimal Ingredients**

Input: bread, onion, tomato, ketchup | Time: 15 min | Goal: Quick and Easy

Output: Bread Upma (290 kcal, 7g protein)

AI notes: Uses exactly what you have. Quick, filling, budget-friendly.

---

**Test Case 5 — Out of scope ingredients**

Input: sushi rice, nori, avocado, salmon | Goal: Healthy

Output: System falls back to closest matching recipes and clearly states these are not in the knowledge base. Does not hallucinate a sushi recipe.

This proves the RAG system is grounded and honest.

---

## Evaluation Criteria Alignment

**Usefulness and Impact (30%)**

Solves a real daily problem every Indian household faces. Unique Indian pantry focus that global recipe apps completely miss. Accurate nutrition data helps health-conscious users make informed decisions every day.

**AI Implementation (25%)**

Two-stage RAG: FAISS semantic search plus ingredient overlap re-ranking. Well-engineered prompts with grounding rules and honest missing ingredient instructions. System correctly refuses to recommend recipes the user cannot make.

**Documentation (25%)**

Detailed README covering problem statement, full architecture explanation, all prompts with reasoning, 5 test cases including out-of-scope test, lessons learned, and future improvements.

**Creativity and Polish (20%)**

Indian-first approach with premium food magazine UI design. Food images per recipe, nutrition comparison charts, ingredient overlap checker, goal-based AI responses, quick example buttons, search history. Looks and feels like a real product.

---

## Lessons Learned

- Pure FAISS retrieval is not enough for ingredient-based recommendations — ingredient overlap re-ranking was essential for accuracy
- The LLM prompt needs the word EXACTLY before listing ingredients — without it the model assumes the user has common pantry items like oil and salt
- Keeping each recipe as one chunk rather than splitting gives much better FAISS retrieval accuracy
- Streamlit renders every st.markdown call as a separate DOM block — unclosed div tags cause visible empty bars in the UI
- Hardcoded Unsplash photo IDs per recipe are more reliable than dynamic URL queries which break when the API changes

---

## Future Improvements

- Add more recipes covering regional Indian cuisines: South Indian, Bengali, Gujarati, Rajasthani, Punjabi
- Allow users to upload their own recipe PDFs to extend the knowledge base dynamically
- Weekly meal planner based on nutrition goals and available ingredients
- Grocery list generator for missing ingredients
- Calorie tracking across the full day
- Voice input for hands-free kitchen use
- Deploy on Streamlit Cloud for public access

---

## Author

**Kiran Belsare**
ALTA School of Technology — AI Builders Fellowship 2026
Project: NutriChef AI — Final Major Project
GitHub: [https://github.com/KiranBelsare/nutrichef-ai](https://github.com/KiranBelsare/NutriChef-AI.git)
Built with: Python, FAISS, Sentence Transformers, OpenRouter, Streamlit
