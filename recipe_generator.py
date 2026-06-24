import ollama

def generate_recipe(ingredients):

    prompt = f"""
You are an intelligent cooking assistant.

Available ingredients:
{ingredients}

Assume common kitchen items are always available:
salt, sugar, oil, water, turmeric, red chili powder,
black pepper, cumin, coriander powder and basic spices.

Rules:

1. Suggest only ONE practical recipe.

2. Prefer common Indian homemade recipes.

3. If only one ingredient is provided, still suggest the most practical recipe possible.

4. Keep steps short and concise.

5. Use:
   - 2 to 3 steps for very simple recipes
   - 4 to 5 steps for medium recipes
   - Maximum 6 steps only for complex recipes

6. Do NOT write long explanations.

7. Do NOT write serving suggestions,
   nutrition facts,
   tips,
   notes,
   introductions,
   extra comments.

8. Assume basic kitchen ingredients are already available.

9. If any extra ingredient is absolutely necessary,
   mention it under:
   "Additional Ingredients Needed"

10. Output format:

Recipe Name:
<recipe name>

Additional Ingredients Needed:
<ingredient list or None>

Steps:
1. ...
2. ...
3. ...

11. If ingredients are completely insufficient,
reply:
"Not enough ingredients available."
"""

    response = ollama.chat(
        model="llama3",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]