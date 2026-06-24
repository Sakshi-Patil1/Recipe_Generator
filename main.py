from database import create_database
from database import save_recipe

from recipe_generator import generate_recipe

create_database()

ingredients = input(
    "\nEnter available ingredients: "
)

recipe = generate_recipe(ingredients)

print("\n")
print("=" * 50)
print("GENERATED RECIPE")
print("=" * 50)

print(recipe)

save_recipe(
    ingredients,
    recipe
)

print("\nRecipe saved successfully!")