"""
recipes.py — NutriChef AI Knowledge Base
50 Indian + everyday recipes with ingredients, nutrition, time, and steps.
This is the RAG knowledge base — loaded into FAISS at startup.
"""

RECIPES = [
    {
        "id": "masala_omelette",
        "name": "Masala Omelette",
        "image_query": "masala omelette indian eggs",
        "ingredients": ["eggs", "onion", "tomato", "green chilli", "coriander", "salt", "oil", "butter"],
        "time_minutes": 10,
        "healthy": True,
        "calories": 220,
        "protein_g": 14,
        "fat_g": 16,
        "carbs_g": 4,
        "servings": 1,
        "tags": ["breakfast", "high protein", "quick", "vegetarian", "indian"],
        "content": """
Recipe: Masala Omelette
Type: Breakfast | Vegetarian | High Protein | Quick
Time: 10 minutes | Servings: 1

Ingredients: 2 eggs, 1 small onion (chopped), 1 small tomato (chopped), 1 green chilli (chopped), fresh coriander, salt, pepper, 1 tsp oil or butter

Nutrition per serving:
- Calories: 220 kcal
- Protein: 14g
- Fat: 16g
- Carbohydrates: 4g
- Fibre: 1g

Steps:
1. Beat 2 eggs with salt and pepper in a bowl
2. Heat oil or butter in a non-stick pan on medium heat
3. Add onion, tomato, green chilli — saute for 1 minute
4. Pour beaten eggs over the vegetables
5. Cook on medium-low heat until edges set
6. Fold omelette in half, cook 1 more minute
7. Garnish with coriander and serve hot with bread or roti

Why it's great: High in protein, ready in 10 minutes, uses basic pantry ingredients. Perfect post-workout breakfast.
"""
    },
    {
        "id": "dal_tadka",
        "name": "Dal Tadka",
        "image_query": "dal tadka indian lentil curry",
        "ingredients": ["toor dal", "arhar dal", "onion", "tomato", "garlic", "ginger", "cumin", "turmeric", "ghee", "red chilli"],
        "time_minutes": 30,
        "healthy": True,
        "calories": 280,
        "protein_g": 16,
        "fat_g": 8,
        "carbs_g": 38,
        "servings": 2,
        "tags": ["lunch", "dinner", "high protein", "vegetarian", "indian", "comfort food"],
        "content": """
Recipe: Dal Tadka
Type: Lunch/Dinner | Vegetarian | High Protein | Comfort Food
Time: 30 minutes | Servings: 2

Ingredients: 1 cup toor dal (arhar dal), 1 onion (chopped), 1 tomato (chopped), 4 garlic cloves, 1 inch ginger, 1 tsp cumin seeds, 1/2 tsp turmeric, 1 tsp ghee, 2 dry red chillies, salt, water

Nutrition per serving:
- Calories: 280 kcal
- Protein: 16g
- Fat: 8g
- Carbohydrates: 38g
- Fibre: 9g

Steps:
1. Wash and pressure cook dal with turmeric and water (3 whistles)
2. Heat ghee in a pan, add cumin seeds until they splutter
3. Add garlic and ginger, saute until golden
4. Add onions, cook until translucent
5. Add tomatoes, cook until mushy
6. Add red chillies and salt
7. Pour tadka over cooked dal, mix well
8. Simmer 5 minutes and serve with rice or roti

Why it's great: Classic Indian comfort food, packed with plant protein and fibre. Budget-friendly and filling.
"""
    },
    {
        "id": "paneer_bhurji",
        "name": "Paneer Bhurji",
        "image_query": "paneer bhurji scrambled cottage cheese indian",
        "ingredients": ["paneer", "onion", "tomato", "capsicum", "turmeric", "cumin", "garam masala", "oil", "coriander"],
        "time_minutes": 15,
        "healthy": True,
        "calories": 320,
        "protein_g": 22,
        "fat_g": 20,
        "carbs_g": 10,
        "servings": 2,
        "tags": ["breakfast", "lunch", "high protein", "vegetarian", "indian", "quick"],
        "content": """
Recipe: Paneer Bhurji
Type: Breakfast/Lunch | Vegetarian | High Protein | Quick
Time: 15 minutes | Servings: 2

Ingredients: 200g paneer (crumbled), 1 onion (finely chopped), 1 tomato (chopped), 1/2 capsicum (chopped), 1/2 tsp turmeric, 1 tsp cumin seeds, 1/2 tsp garam masala, 1 tbsp oil, fresh coriander, salt

Nutrition per serving:
- Calories: 320 kcal
- Protein: 22g
- Fat: 20g
- Carbohydrates: 10g
- Fibre: 2g

Steps:
1. Heat oil in a pan, add cumin seeds
2. Add onion, saute until golden brown
3. Add capsicum, cook 2 minutes
4. Add tomato, cook until soft and oil separates
5. Add turmeric, garam masala, salt
6. Add crumbled paneer, mix well
7. Cook on medium heat for 3-4 minutes
8. Garnish with coriander, serve with roti or bread

Why it's great: Extremely high in protein, ready in 15 minutes. Great post-workout meal or quick lunch.
"""
    },
    {
        "id": "aloo_poha",
        "name": "Aloo Poha",
        "image_query": "poha indian breakfast flattened rice",
        "ingredients": ["poha", "potato", "onion", "mustard seeds", "curry leaves", "turmeric", "green chilli", "oil", "lemon", "coriander"],
        "time_minutes": 20,
        "healthy": True,
        "calories": 250,
        "protein_g": 5,
        "fat_g": 7,
        "carbs_g": 42,
        "servings": 2,
        "tags": ["breakfast", "light", "vegetarian", "indian", "quick"],
        "content": """
Recipe: Aloo Poha
Type: Breakfast | Vegetarian | Light | Quick
Time: 20 minutes | Servings: 2

Ingredients: 2 cups poha (flattened rice), 1 medium potato (boiled, diced), 1 onion (chopped), 1 tsp mustard seeds, 8-10 curry leaves, 1/4 tsp turmeric, 1-2 green chillies, 1 tbsp oil, juice of half lemon, fresh coriander, salt, sugar (optional)

Nutrition per serving:
- Calories: 250 kcal
- Protein: 5g
- Fat: 7g
- Carbohydrates: 42g
- Fibre: 3g

Steps:
1. Rinse poha gently in water, drain and keep aside for 5 minutes
2. Heat oil, add mustard seeds and let them splutter
3. Add curry leaves and green chilli
4. Add onion, saute until soft
5. Add boiled potato, mix gently
6. Add turmeric and salt
7. Add softened poha, mix carefully without breaking
8. Add lemon juice, garnish with coriander
9. Serve warm with green chutney

Why it's great: Light on the stomach, quick to make, great for breakfast or evening snack.
"""
    },
    {
        "id": "egg_fried_rice",
        "name": "Egg Fried Rice",
        "image_query": "egg fried rice indian style",
        "ingredients": ["rice", "eggs", "onion", "carrot", "capsicum", "soy sauce", "pepper", "oil", "garlic", "spring onion"],
        "time_minutes": 20,
        "healthy": False,
        "calories": 380,
        "protein_g": 14,
        "fat_g": 12,
        "carbs_g": 55,
        "servings": 2,
        "tags": ["lunch", "dinner", "quick", "leftover rice", "indo-chinese"],
        "content": """
Recipe: Egg Fried Rice
Type: Lunch/Dinner | Indo-Chinese | Quick
Time: 20 minutes | Servings: 2

Ingredients: 2 cups cooked rice (day-old works best), 2 eggs, 1 onion (chopped), 1 carrot (finely diced), 1/2 capsicum (diced), 2 tbsp soy sauce, black pepper, 2 tbsp oil, 3 garlic cloves (minced), spring onion for garnish

Nutrition per serving:
- Calories: 380 kcal
- Protein: 14g
- Fat: 12g
- Carbohydrates: 55g
- Fibre: 3g

Steps:
1. Heat oil in a wok or large pan on high heat
2. Add garlic, saute for 30 seconds
3. Add onion, carrot, capsicum — stir fry on high heat for 3 minutes
4. Push vegetables to side, scramble eggs in the pan
5. Mix scrambled eggs with vegetables
6. Add cooked rice, toss well
7. Add soy sauce, black pepper, salt if needed
8. Garnish with spring onion and serve hot

Why it's great: Great way to use leftover rice. Quick, filling, and tasty.
"""
    },
    {
        "id": "banana_oats_smoothie",
        "name": "Banana Oats Protein Smoothie",
        "image_query": "banana oats smoothie healthy",
        "ingredients": ["banana", "oats", "milk", "honey", "peanut butter", "cinnamon"],
        "time_minutes": 5,
        "healthy": True,
        "calories": 310,
        "protein_g": 12,
        "fat_g": 8,
        "carbs_g": 50,
        "servings": 1,
        "tags": ["breakfast", "snack", "no cook", "high protein", "quick", "healthy"],
        "content": """
Recipe: Banana Oats Protein Smoothie
Type: Breakfast/Snack | No Cook | Healthy | Quick
Time: 5 minutes | Servings: 1

Ingredients: 1 ripe banana, 3 tbsp rolled oats, 1 cup milk (dairy or plant-based), 1 tsp honey, 1 tbsp peanut butter, a pinch of cinnamon

Nutrition per serving:
- Calories: 310 kcal
- Protein: 12g
- Fat: 8g
- Carbohydrates: 50g
- Fibre: 4g

Steps:
1. Add all ingredients to a blender
2. Blend for 60 seconds until smooth
3. Pour into a glass
4. Optional: top with sliced banana or a drizzle of honey
5. Drink immediately for best taste and nutrition

Why it's great: Takes 5 minutes, no cooking needed. Great pre-workout energy boost or quick healthy breakfast.
"""
    },
    {
        "id": "rajma_chawal",
        "name": "Rajma Chawal",
        "image_query": "rajma chawal kidney beans rice indian",
        "ingredients": ["rajma", "kidney beans", "onion", "tomato", "garlic", "ginger", "cumin", "garam masala", "oil", "rice"],
        "time_minutes": 45,
        "healthy": True,
        "calories": 480,
        "protein_g": 20,
        "fat_g": 9,
        "carbs_g": 78,
        "servings": 2,
        "tags": ["lunch", "dinner", "high protein", "vegetarian", "indian", "comfort food", "filling"],
        "content": """
Recipe: Rajma Chawal
Type: Lunch/Dinner | Vegetarian | High Protein | Comfort Food
Time: 45 minutes (with soaked rajma) | Servings: 2

Ingredients: 1 cup rajma (kidney beans, soaked overnight), 2 cups rice, 1 large onion (pureed), 2 tomatoes (pureed), 5 garlic cloves, 1 inch ginger, 1 tsp cumin, 1 tsp garam masala, 1/2 tsp turmeric, 1 tsp coriander powder, 2 tbsp oil, salt, fresh coriander

Nutrition per serving:
- Calories: 480 kcal
- Protein: 20g
- Fat: 9g
- Carbohydrates: 78g
- Fibre: 14g

Steps:
1. Pressure cook soaked rajma with salt and water (5-6 whistles)
2. Cook rice separately
3. Heat oil, add cumin seeds
4. Add onion puree, cook until golden (10 minutes)
5. Add ginger-garlic paste, cook 2 minutes
6. Add tomato puree, cook until oil separates
7. Add all spices, mix well
8. Add pressure cooked rajma with its water
9. Simmer 15 minutes until thick gravy forms
10. Garnish with coriander, serve over rice

Why it's great: The ultimate Indian comfort food. Very high fibre and protein, extremely filling and nutritious.
"""
    },
    {
        "id": "bread_upma",
        "name": "Bread Upma",
        "image_query": "bread upma indian breakfast",
        "ingredients": ["bread", "onion", "tomato", "capsicum", "mustard seeds", "curry leaves", "turmeric", "oil", "lemon"],
        "time_minutes": 15,
        "healthy": False,
        "calories": 290,
        "protein_g": 7,
        "fat_g": 10,
        "carbs_g": 44,
        "servings": 2,
        "tags": ["breakfast", "quick", "leftover bread", "vegetarian", "indian", "budget"],
        "content": """
Recipe: Bread Upma
Type: Breakfast | Vegetarian | Quick | Budget-Friendly
Time: 15 minutes | Servings: 2

Ingredients: 6 bread slices (cut into small cubes), 1 onion (chopped), 1 tomato (chopped), 1/2 capsicum (chopped), 1 tsp mustard seeds, 8 curry leaves, 1/4 tsp turmeric, 1 tsp oil, juice of half lemon, salt, coriander

Nutrition per serving:
- Calories: 290 kcal
- Protein: 7g
- Fat: 10g
- Carbohydrates: 44g
- Fibre: 3g

Steps:
1. Heat oil in a pan, add mustard seeds and curry leaves
2. Add onion and saute until soft
3. Add capsicum, cook 2 minutes
4. Add tomato, cook until soft
5. Add turmeric and salt
6. Add bread cubes, toss well to coat with masala
7. Cook on medium heat for 3-4 minutes until slightly crispy
8. Add lemon juice, garnish with coriander

Why it's great: Uses leftover or stale bread. Ready in 15 minutes, very budget-friendly.
"""
    },
    {
        "id": "moong_dal_chilla",
        "name": "Moong Dal Chilla",
        "image_query": "moong dal chilla pancake healthy indian",
        "ingredients": ["moong dal", "onion", "green chilli", "ginger", "coriander", "cumin", "oil", "salt"],
        "time_minutes": 20,
        "healthy": True,
        "calories": 180,
        "protein_g": 12,
        "fat_g": 4,
        "carbs_g": 26,
        "servings": 2,
        "tags": ["breakfast", "high protein", "low fat", "vegetarian", "indian", "healthy"],
        "content": """
Recipe: Moong Dal Chilla
Type: Breakfast | Vegetarian | High Protein | Low Fat | Healthy
Time: 20 minutes (+ soaking) | Servings: 2

Ingredients: 1 cup moong dal (soaked 4 hours), 1 small onion (chopped), 1 green chilli, 1/2 inch ginger, fresh coriander, 1/2 tsp cumin powder, salt, oil for cooking

Nutrition per serving (2 chillas):
- Calories: 180 kcal
- Protein: 12g
- Fat: 4g
- Carbohydrates: 26g
- Fibre: 6g

Steps:
1. Drain soaked moong dal and blend with ginger, green chilli and a little water to a smooth batter
2. Add chopped onion, coriander, cumin, salt to the batter
3. Heat a non-stick tawa/pan on medium heat, grease lightly
4. Pour a ladleful of batter and spread in a circle
5. Drizzle a few drops of oil around the edges
6. Cook until bottom is golden (3-4 minutes)
7. Flip and cook 2 more minutes
8. Serve with green chutney or yogurt

Why it's great: Extremely high in protein and fibre, very low in fat. One of the healthiest Indian breakfasts.
"""
    },
    {
        "id": "maggi_masala",
        "name": "Loaded Masala Maggi",
        "image_query": "masala maggi noodles indian",
        "ingredients": ["maggi noodles", "onion", "tomato", "capsicum", "egg", "butter", "maggi masala", "water"],
        "time_minutes": 10,
        "healthy": False,
        "calories": 420,
        "protein_g": 11,
        "fat_g": 18,
        "carbs_g": 55,
        "servings": 1,
        "tags": ["snack", "quick", "comfort food", "indulgent", "student food"],
        "content": """
Recipe: Loaded Masala Maggi
Type: Snack/Meal | Quick | Comfort Food | Indulgent
Time: 10 minutes | Servings: 1

Ingredients: 1 pack Maggi noodles + masala, 1 small onion (chopped), 1 small tomato (chopped), 1/4 capsicum (chopped), 1 egg (optional), 1 tsp butter, extra chilli flakes

Nutrition per serving:
- Calories: 420 kcal
- Protein: 11g
- Fat: 18g
- Carbohydrates: 55g
- Fibre: 2g

Steps:
1. Melt butter in a pan, saute onion until soft
2. Add capsicum and tomato, cook 2 minutes
3. Add 1.5 cups water, bring to boil
4. Add Maggi noodles and masala
5. Cook 2 minutes on medium heat
6. If adding egg, crack it in and stir immediately
7. Cook until desired consistency — saucy or dry
8. Add extra chilli flakes for kick

Why it's great: The classic student comfort food. Quick, satisfying, customizable.
"""
    },
    {
        "id": "curd_rice",
        "name": "Curd Rice",
        "image_query": "curd rice south indian yogurt rice",
        "ingredients": ["rice", "curd", "yogurt", "mustard seeds", "curry leaves", "green chilli", "ginger", "pomegranate", "oil", "salt"],
        "time_minutes": 15,
        "healthy": True,
        "calories": 300,
        "protein_g": 8,
        "fat_g": 6,
        "carbs_g": 52,
        "servings": 2,
        "tags": ["lunch", "light", "probiotic", "south indian", "cooling", "vegetarian"],
        "content": """
Recipe: Curd Rice
Type: Lunch | Vegetarian | Light | Probiotic | South Indian
Time: 15 minutes | Servings: 2

Ingredients: 2 cups cooked rice, 1 cup thick curd/yogurt, 1 tsp mustard seeds, 8-10 curry leaves, 1 green chilli (chopped), 1/2 inch ginger (grated), 1/4 cup pomegranate seeds (optional), 1 tsp oil, salt, fresh coriander

Nutrition per serving:
- Calories: 300 kcal
- Protein: 8g
- Fat: 6g
- Carbohydrates: 52g
- Fibre: 1g

Steps:
1. Mash slightly cooled cooked rice with a fork
2. Mix in curd/yogurt while rice is warm
3. Add salt, mix well
4. Heat oil in a small pan for tadka
5. Add mustard seeds, let splutter
6. Add curry leaves and green chilli
7. Pour tadka over curd rice
8. Add grated ginger and mix
9. Garnish with pomegranate seeds and coriander
10. Serve immediately or refrigerate

Why it's great: Cooling, probiotic-rich, very easy to digest. Perfect for summer or upset stomach.
"""
    },
    {
        "id": "peanut_butter_toast",
        "name": "Peanut Butter Banana Toast",
        "image_query": "peanut butter banana toast healthy breakfast",
        "ingredients": ["bread", "peanut butter", "banana", "honey", "cinnamon"],
        "time_minutes": 5,
        "healthy": True,
        "calories": 350,
        "protein_g": 10,
        "fat_g": 14,
        "carbs_g": 48,
        "servings": 1,
        "tags": ["breakfast", "no cook", "quick", "high protein", "healthy", "snack"],
        "content": """
Recipe: Peanut Butter Banana Toast
Type: Breakfast/Snack | No Cook | Quick | Healthy
Time: 5 minutes | Servings: 1

Ingredients: 2 bread slices (toasted), 2 tbsp peanut butter, 1 ripe banana (sliced), 1 tsp honey, a pinch of cinnamon

Nutrition per serving:
- Calories: 350 kcal
- Protein: 10g
- Fat: 14g
- Carbohydrates: 48g
- Fibre: 4g

Steps:
1. Toast bread slices until golden
2. Spread peanut butter generously on both slices
3. Layer banana slices on top
4. Drizzle with honey
5. Sprinkle cinnamon
6. Serve immediately

Why it's great: Ready in 5 minutes, no cooking. Perfect balance of carbs, protein and healthy fats for sustained energy.
"""
    },
    {
        "id": "vegetable_khichdi",
        "name": "Vegetable Khichdi",
        "image_query": "vegetable khichdi dal rice healthy indian",
        "ingredients": ["rice", "moong dal", "carrot", "peas", "potato", "cumin", "turmeric", "ghee", "ginger", "salt"],
        "time_minutes": 30,
        "healthy": True,
        "calories": 340,
        "protein_g": 14,
        "fat_g": 7,
        "carbs_g": 58,
        "servings": 2,
        "tags": ["lunch", "dinner", "light", "comfort food", "sick food", "vegetarian", "indian", "one pot"],
        "content": """
Recipe: Vegetable Khichdi
Type: Lunch/Dinner | Vegetarian | Light | One-Pot Comfort Meal
Time: 30 minutes | Servings: 2

Ingredients: 1/2 cup rice, 1/2 cup moong dal (split yellow), 1 carrot (diced), 1/2 cup peas, 1 small potato (diced), 1 tsp cumin seeds, 1/2 tsp turmeric, 1 tsp ghee, 1 inch ginger (grated), salt, 3 cups water

Nutrition per serving:
- Calories: 340 kcal
- Protein: 14g
- Fat: 7g
- Carbohydrates: 58g
- Fibre: 7g

Steps:
1. Wash rice and dal together, soak 15 minutes
2. Heat ghee in a pressure cooker
3. Add cumin seeds, let splutter
4. Add ginger, saute 30 seconds
5. Add all vegetables, stir fry 2 minutes
6. Add drained rice and dal, mix well
7. Add turmeric, salt and water
8. Pressure cook 3 whistles
9. Let pressure release naturally
10. Serve hot with ghee drizzled on top and pickle on the side

Why it's great: Complete one-pot meal, very easy to digest, great when sick or tired. All essential nutrients in one bowl.
"""
    },
    {
        "id": "sprouts_salad",
        "name": "Sprouts Salad",
        "image_query": "sprouts salad healthy indian protein",
        "ingredients": ["moong sprouts", "cucumber", "tomato", "onion", "lemon", "chaat masala", "coriander", "green chilli"],
        "time_minutes": 10,
        "healthy": True,
        "calories": 120,
        "protein_g": 9,
        "fat_g": 1,
        "carbs_g": 20,
        "servings": 1,
        "tags": ["snack", "no cook", "high protein", "low calorie", "healthy", "weight loss", "vegetarian"],
        "content": """
Recipe: Sprouts Salad
Type: Snack | No Cook | High Protein | Low Calorie | Weight Loss Friendly
Time: 10 minutes | Servings: 1

Ingredients: 1 cup moong sprouts, 1/2 cucumber (diced), 1 small tomato (diced), 1/4 onion (finely chopped), juice of 1 lemon, 1/2 tsp chaat masala, fresh coriander, 1 green chilli (optional), salt

Nutrition per serving:
- Calories: 120 kcal
- Protein: 9g
- Fat: 1g
- Carbohydrates: 20g
- Fibre: 5g

Steps:
1. Rinse sprouts and optionally steam for 3 minutes for better digestion
2. In a bowl, combine sprouts, cucumber, tomato, onion
3. Add lemon juice, chaat masala, salt
4. Add chopped coriander and green chilli
5. Toss everything together
6. Taste and adjust lemon and salt
7. Serve immediately for best crunch

Why it's great: One of the highest protein-to-calorie ratio snacks. Perfect for weight loss or healthy snacking.
"""
    },
    {
        "id": "cheesy_pasta",
        "name": "Cheesy Tomato Pasta",
        "image_query": "cheesy tomato pasta indian style",
        "ingredients": ["pasta", "tomato", "onion", "garlic", "cheese", "butter", "oregano", "chilli flakes", "milk"],
        "time_minutes": 25,
        "healthy": False,
        "calories": 460,
        "protein_g": 14,
        "fat_g": 16,
        "carbs_g": 65,
        "servings": 2,
        "tags": ["dinner", "comfort food", "indulgent", "quick", "kids friendly"],
        "content": """
Recipe: Cheesy Tomato Pasta
Type: Dinner | Comfort Food | Indulgent
Time: 25 minutes | Servings: 2

Ingredients: 2 cups pasta (any shape), 2 tomatoes (pureed or chopped), 1 onion (finely chopped), 4 garlic cloves (minced), 1/2 cup grated cheese (processed or mozzarella), 1 tbsp butter, 1 tsp oregano, 1/2 tsp chilli flakes, 1/4 cup milk, salt, pepper

Nutrition per serving:
- Calories: 460 kcal
- Protein: 14g
- Fat: 16g
- Carbohydrates: 65g
- Fibre: 4g

Steps:
1. Boil pasta in salted water until al dente, drain and keep aside
2. Heat butter in a pan, add garlic and saute until fragrant
3. Add onion, cook until translucent
4. Add tomatoes, cook until sauce thickens (8-10 minutes)
5. Add oregano, chilli flakes, salt and pepper
6. Add milk, stir well
7. Add cooked pasta, toss to coat
8. Add half the cheese, mix well
9. Top with remaining cheese, serve hot

Why it's great: Kid-friendly, comforting, filling. Great for when you want something indulgent and satisfying.
"""
    },
    {
        "id": "banana_pancakes",
        "name": "2-Ingredient Banana Pancakes",
        "image_query": "banana pancakes healthy 2 ingredient",
        "ingredients": ["banana", "eggs", "cinnamon", "honey"],
        "time_minutes": 10,
        "healthy": True,
        "calories": 190,
        "protein_g": 10,
        "fat_g": 6,
        "carbs_g": 27,
        "servings": 1,
        "tags": ["breakfast", "healthy", "gluten free", "quick", "no flour", "high protein"],
        "content": """
Recipe: 2-Ingredient Banana Pancakes
Type: Breakfast | Healthy | Gluten-Free | Quick
Time: 10 minutes | Servings: 1

Ingredients: 1 ripe banana, 2 eggs, pinch of cinnamon, honey to serve

Nutrition per serving:
- Calories: 190 kcal
- Protein: 10g
- Fat: 6g
- Carbohydrates: 27g
- Fibre: 2g

Steps:
1. Mash banana in a bowl until completely smooth
2. Crack eggs into the bowl, mix well with banana
3. Add pinch of cinnamon, mix
4. Heat a non-stick pan on medium-low heat, lightly grease
5. Pour small amounts of batter (they are delicate)
6. Cook until bubbles form and edges look set (2-3 minutes)
7. Flip carefully and cook 1-2 more minutes
8. Serve with honey drizzle

Why it's great: No flour, no sugar added, gluten-free. Uses only 2 ingredients you likely already have. Surprisingly tasty.
"""
    },
    {
        "id": "aloo_sabzi",
        "name": "Jeera Aloo",
        "image_query": "jeera aloo potato indian sabzi",
        "ingredients": ["potato", "cumin", "turmeric", "coriander powder", "amchur", "oil", "coriander leaves", "green chilli"],
        "time_minutes": 20,
        "healthy": True,
        "calories": 200,
        "protein_g": 4,
        "fat_g": 7,
        "carbs_g": 32,
        "servings": 2,
        "tags": ["lunch", "dinner", "side dish", "vegetarian", "indian", "budget", "vegan"],
        "content": """
Recipe: Jeera Aloo
Type: Side Dish | Vegetarian | Budget-Friendly | Indian
Time: 20 minutes | Servings: 2

Ingredients: 3 medium potatoes (boiled and cubed), 1 tsp cumin seeds, 1/2 tsp turmeric, 1 tsp coriander powder, 1/2 tsp amchur (dry mango powder), 1-2 green chillies, 1.5 tbsp oil, fresh coriander, salt

Nutrition per serving:
- Calories: 200 kcal
- Protein: 4g
- Fat: 7g
- Carbohydrates: 32g
- Fibre: 4g

Steps:
1. Boil and peel potatoes, cut into medium cubes
2. Heat oil in a pan on medium heat
3. Add cumin seeds, let them splutter and turn golden
4. Add green chilli, saute 30 seconds
5. Add boiled potatoes, spread in pan
6. Add turmeric, coriander powder, salt
7. Toss gently to coat, cook on medium heat 5 minutes
8. Add amchur, toss again
9. Garnish with fresh coriander
10. Serve with dal, roti or as a side

Why it's great: Super simple, uses only pantry staples. Great side dish for any Indian meal.
"""
    },
    {
        "id": "overnight_oats",
        "name": "Overnight Oats",
        "image_query": "overnight oats healthy breakfast jar",
        "ingredients": ["oats", "milk", "yogurt", "banana", "honey", "chia seeds", "berries"],
        "time_minutes": 5,
        "healthy": True,
        "calories": 340,
        "protein_g": 13,
        "fat_g": 7,
        "carbs_g": 58,
        "servings": 1,
        "tags": ["breakfast", "no cook", "healthy", "meal prep", "high fibre", "quick"],
        "content": """
Recipe: Overnight Oats
Type: Breakfast | No Cook | Healthy | Meal Prep
Time: 5 minutes prep + overnight rest | Servings: 1

Ingredients: 1/2 cup rolled oats, 1/2 cup milk, 1/4 cup yogurt, 1/2 banana (mashed), 1 tsp honey, 1 tsp chia seeds (optional), berries or fruit to top

Nutrition per serving:
- Calories: 340 kcal
- Protein: 13g
- Fat: 7g
- Carbohydrates: 58g
- Fibre: 6g

Steps:
1. In a jar or container, add rolled oats
2. Add milk, yogurt, mashed banana
3. Add honey and chia seeds
4. Stir everything together well
5. Seal the jar and refrigerate overnight (minimum 6 hours)
6. In the morning, stir again — it will be thick and creamy
7. Add toppings: fresh fruit, more honey, nuts
8. Eat cold directly from the jar

Why it's great: Zero morning effort — just grab and eat. Extremely filling and nutritious. Perfect for busy mornings.
"""
    },
    {
        "id": "chicken_curry",
        "name": "Simple Chicken Curry",
        "image_query": "chicken curry indian homestyle",
        "ingredients": ["chicken", "onion", "tomato", "garlic", "ginger", "curd", "turmeric", "red chilli", "garam masala", "oil"],
        "time_minutes": 45,
        "healthy": True,
        "calories": 380,
        "protein_g": 35,
        "fat_g": 18,
        "carbs_g": 14,
        "servings": 2,
        "tags": ["lunch", "dinner", "high protein", "non-vegetarian", "indian", "low carb"],
        "content": """
Recipe: Simple Chicken Curry
Type: Lunch/Dinner | Non-Vegetarian | High Protein | Indian
Time: 45 minutes | Servings: 2

Ingredients: 500g chicken (curry cut), 1 large onion (pureed), 2 tomatoes (pureed), 5 garlic cloves, 1.5 inch ginger, 2 tbsp curd/yogurt, 1/2 tsp turmeric, 1 tsp red chilli powder, 1.5 tsp garam masala, 1 tsp coriander powder, 2 tbsp oil, salt, coriander for garnish

Nutrition per serving:
- Calories: 380 kcal
- Protein: 35g
- Fat: 18g
- Carbohydrates: 14g
- Fibre: 3g

Steps:
1. Marinate chicken in curd, turmeric, half the red chilli and salt for 20 minutes
2. Heat oil in a pan, add onion puree and cook until deep golden (12-15 minutes)
3. Add ginger-garlic paste, cook 3 minutes
4. Add tomato puree, cook until oil separates
5. Add remaining spices, mix well
6. Add marinated chicken, stir to coat with masala
7. Cook on high heat 5 minutes to sear
8. Add 1 cup water, cover and simmer 20 minutes until chicken is cooked
9. Garnish with coriander, serve with rice or roti

Why it's great: Classic home-style chicken curry. Extremely high in protein, very satisfying. Freezes well.
"""
    },
    {
        "id": "greek_yogurt_bowl",
        "name": "Protein Yogurt Bowl",
        "image_query": "yogurt bowl healthy protein fruits nuts",
        "ingredients": ["greek yogurt", "curd", "honey", "banana", "mixed nuts", "granola", "berries"],
        "time_minutes": 5,
        "healthy": True,
        "calories": 280,
        "protein_g": 18,
        "fat_g": 8,
        "carbs_g": 36,
        "servings": 1,
        "tags": ["breakfast", "snack", "no cook", "high protein", "quick", "healthy"],
        "content": """
Recipe: Protein Yogurt Bowl
Type: Breakfast/Snack | No Cook | High Protein | Quick
Time: 5 minutes | Servings: 1

Ingredients: 1 cup thick curd or Greek yogurt, 1 tsp honey, 1/2 banana (sliced), 2 tbsp mixed nuts (almonds, walnuts), 2 tbsp granola (optional), fresh berries or pomegranate seeds

Nutrition per serving:
- Calories: 280 kcal
- Protein: 18g
- Fat: 8g
- Carbohydrates: 36g
- Fibre: 3g

Steps:
1. Spoon thick curd or Greek yogurt into a bowl
2. Drizzle honey on top
3. Arrange banana slices on one side
4. Add mixed nuts on the other side
5. Sprinkle granola over the top
6. Add berries or pomegranate seeds
7. Eat immediately — don't let granola get soggy

Why it's great: One of the highest protein breakfasts you can make with no cooking. Looks great for photos too!
"""
    },
    {
        "id": "tomato_soup",
        "name": "Homemade Tomato Soup",
        "image_query": "homemade tomato soup creamy indian",
        "ingredients": ["tomato", "onion", "garlic", "butter", "cream", "basil", "pepper", "sugar", "salt"],
        "time_minutes": 25,
        "healthy": True,
        "calories": 160,
        "protein_g": 4,
        "fat_g": 7,
        "carbs_g": 22,
        "servings": 2,
        "tags": ["soup", "light", "dinner", "healthy", "vegetarian", "low calorie", "comfort"],
        "content": """
Recipe: Homemade Tomato Soup
Type: Soup/Dinner | Vegetarian | Light | Low Calorie | Comfort Food
Time: 25 minutes | Servings: 2

Ingredients: 4 large tomatoes (roughly chopped), 1 onion (chopped), 3 garlic cloves, 1 tbsp butter, 2 tbsp fresh cream (optional), 1/2 tsp black pepper, pinch of sugar, fresh basil or coriander, salt, 1 cup water

Nutrition per serving:
- Calories: 160 kcal
- Protein: 4g
- Fat: 7g
- Carbohydrates: 22g
- Fibre: 5g

Steps:
1. Heat butter in a pan, add garlic and onion
2. Saute until onion is soft and translucent
3. Add chopped tomatoes, cook on medium heat 10 minutes until very soft
4. Add water, salt, pepper, pinch of sugar
5. Let cool slightly, then blend until smooth
6. Strain through a sieve for silky smooth texture (optional)
7. Return to pan, heat gently
8. Add cream if using, stir
9. Garnish with fresh basil and a swirl of cream
10. Serve with bread or toast

Why it's great: Very low calorie but extremely filling. Great for weight loss or cold evenings. Packed with lycopene.
"""
    },
    {
        "id": "mixed_veg_paratha",
        "name": "Mixed Veg Paratha",
        "image_query": "vegetable paratha indian flatbread",
        "ingredients": ["wheat flour", "potato", "carrot", "cabbage", "onion", "cumin", "coriander", "green chilli", "ghee", "oil"],
        "time_minutes": 30,
        "healthy": True,
        "calories": 290,
        "protein_g": 8,
        "fat_g": 9,
        "carbs_g": 46,
        "servings": 2,
        "tags": ["breakfast", "lunch", "vegetarian", "indian", "filling", "kids friendly"],
        "content": """
Recipe: Mixed Veg Paratha
Type: Breakfast/Lunch | Vegetarian | Filling | Indian
Time: 30 minutes | Servings: 2 (4 parathas)

Ingredients: 2 cups wheat flour, 1 potato (boiled, mashed), 1 carrot (grated), 1/2 cup cabbage (finely shredded), 1 small onion (finely chopped), 1 tsp cumin, 1 tsp coriander powder, 1 green chilli, ghee or oil for cooking, salt, water for dough

Nutrition per serving (2 parathas):
- Calories: 290 kcal
- Protein: 8g
- Fat: 9g
- Carbohydrates: 46g
- Fibre: 6g

Steps:
1. Mix all vegetables together with spices and salt for filling
2. Knead wheat flour with water and a pinch of salt into smooth dough
3. Divide dough into 4 balls
4. Roll each ball into a small circle
5. Place 2 tbsp of filling in centre, seal the edges
6. Roll gently into flat paratha
7. Cook on hot tawa, apply ghee on both sides
8. Cook until golden brown spots appear on both sides
9. Serve hot with curd, pickle or butter

Why it's great: Complete meal in itself, loaded with vegetables. Great for kids and adults alike.
"""
    },
]
