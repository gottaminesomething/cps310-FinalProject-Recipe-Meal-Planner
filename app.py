"""CPS 310 Recipe & Meal Planner starter application."""

from recipe_utils import filter_by_category, load_config, load_recipes, search_by_name, load_favorites
import Objects as obj
import random

def display_recipe(recipe):
	"""Display one recipe in a readable format."""
	print(f"\n{recipe['name']}")
	print("-" * len(recipe["name"]))
	print(f"Category: {recipe['category']}")
	print(f"Servings: {recipe['servings']}")
	print(f"Prep time: {recipe['prep_time']} minutes")
	print(f"Cook time: {recipe['cook_time']} minutes")
	print("Ingredients:")
	for ingredient in recipe["ingredients"]:
		print(f"- {ingredient['quantity']} {ingredient['unit']} {ingredient['name']}")


def list_recipes(recipes):
	"""Display a numbered list of recipe names."""
	if not recipes:
		print("\nNo recipes found.")
		return

	print("\nRecipes")
	print("-------")
	for index, recipe in enumerate(recipes, start=1):
		print(f"{index}. {recipe['name']} ({recipe['category']})")


def choose_recipe(recipes):
	"""Prompt the user to select and view a recipe."""
	list_recipes(recipes)
	if not recipes:
		return

	try:
		selection = int(input("\nEnter recipe number: "))
	except ValueError:
		print("Invalid selection.")
		return

	if selection < 1 or selection > len(recipes):
		print("Invalid selection.")
		return

	display_recipe(recipes[selection - 1])

def favorite_recipies(add, recipes):
	try:
		selection = int(add)
	except ValueError:
		print("Invalid selection.")
		return

	if selection < 1 or selection > len(recipes):
		print("Invalid selection.")
		return

	recipe = recipes[selection - 1]
	for fav in obj.favoriteList:
		if fav.name == recipe["name"]:
			print("Recipe is already a favorite.")
			return		
	ingredients = []
	for item in recipe["ingredients"]:
		ingredients.append(obj.ingredient(
			item["name"],
			item["quantity"],
			item["unit"]
		))
	obj.favoriteList.append(obj.favorite(
		recipe["name"],
		recipe["category"],
		recipe["servings"],
		recipe["prep_time"],
		recipe["cook_time"],
		ingredients
	))

def view_favorites(favorites):
	"""Display a numbered list of recipe names."""
	if not favorites:
		print("\nNo favorites found.")
		return

	print("\nfavorites")
	print("-------")
	for index, recipe in enumerate(favorites, start=1):
		print(f"{index}. {recipe.name} ({recipe.category})")

def get_random_meal(recipes):
	if not recipes:
		return
	getrandom = random.randrange(1,len(recipes)+1)
	display_recipe(recipes[getrandom - 1])

def generate_grocery_list(favorites):
	#look at favorites list, pull all ingredients with count 1, increment count on subsequent same items, print the result
	ingredients = []
	for fav in favorites:
		for item in fav.ingredients:
			if item in ingredients:
				index = ingredients.index(item)
				ingredients[index].count += 1
				ingredients[index].quantity += item.quantity
			else:
				ingredients.append(obj.ingredient(
					item.name,
					item.quantity,
					item.unit
					))
	print("Grocery List")
	print("==============")
	print(f"{'Name':<20} {'Qty':<5} {'Unit':<10} {'Count':<5}")
	for item in ingredients:
		print(f"{item.name:<20} {item.quantity:<5} {item.unit:<10} {item.count:<5}")

def main():
	"""Run the starter Recipe & Meal Planner."""
	config = load_config("config.json")
	recipes = load_recipes(config["recipe_file"])
	load_favorites(config["favorite_file"], obj.favoriteList)

	while True:
		print(f"\n{config['app_title']}")
		print("=" * len(config["app_title"]))
		print("1. List all recipes")
		print("2. Search recipes by name")
		print("3. Filter recipes by category")
		print("4. View recipe details")
		print("5. Add to favorites")
		print("6. View favorites")
		print("7. Get a Random Meal")
		print("8. Generate Grocery list")
		print("9. Exit")

		choice = input("\nChoose an option: ").strip()

		if choice == "1":
			list_recipes(recipes)
		elif choice == "2":
			term = input("Enter recipe name: ").strip()
			list_recipes(search_by_name(recipes, term))
		elif choice == "3":
			category = input("Enter category: ").strip()
			list_recipes(filter_by_category(recipes, category))
		elif choice == "4":
			choose_recipe(recipes)
		elif choice == "5":
			addFavorite = input("Recipe Number: ").strip()
			favorite_recipies(addFavorite, recipes)
		elif choice == "6":
			view_favorites(obj.favoriteList)
		elif choice == "7":
			get_random_meal(recipes)
		elif choice == "8":
			generate_grocery_list(obj.favoriteList)
		elif choice == "9":
			print("Goodbye!")
			break
		else:
			print("Invalid option. Please choose 1-9.")


if __name__ == "__main__":
	main()
