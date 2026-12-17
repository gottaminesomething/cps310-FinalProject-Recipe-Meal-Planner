"""Tests for favorites, random meal suggestions, and grocery lists."""

import pytest

import app
import Objects as obj


@pytest.fixture
def recipes():
	return [
		{
			"name": "Berry Smoothie",
			"category": "Snack",
			"servings": 2,
			"prep_time": 5,
			"cook_time": 0,
			"ingredients": [
				{"name": "Milk", "quantity": 1, "unit": "cup"},
				{"name": "Berries", "quantity": 0.5, "unit": "cup"},
			],
		},
		{
			"name": "Oatmeal",
			"category": "Breakfast",
			"servings": 1,
			"prep_time": 2,
			"cook_time": 8,
			"ingredients": [{"name": "Milk", "quantity": 0.5, "unit": "cup"}],
		},
	]


@pytest.fixture
def favorites(monkeypatch):
	monkeypatch.setattr(obj, "favoriteList", [])
	return obj.favoriteList


def test_favorite_recipies_copies_recipe_details(recipes, favorites):
	app.favorite_recipies("1", recipes)

	assert len(favorites) == 1
	recipe = favorites[0]
	assert recipe.name == "Berry Smoothie"
	assert recipe.category == "Snack"
	assert recipe.servings == 2
	assert recipe.preptime == 5
	assert recipe.cooktime == 0
	assert [(item.name, item.quantity, item.unit) for item in recipe.ingredients] == [
		("Milk", 1, "cup"),
		("Berries", 0.5, "cup"),
	]


def test_favorite_recipies_prevents_duplicates(recipes, favorites, capsys):
	app.favorite_recipies("2", recipes)
	app.favorite_recipies("2", recipes)

	assert [recipe.name for recipe in favorites] == ["Oatmeal"]
	assert "already a favorite" in capsys.readouterr().out


@pytest.mark.parametrize("selection", ["0", "-1", "3", "abc", ""])
def test_favorite_recipies_rejects_invalid_selection(selection, recipes, favorites):
	app.favorite_recipies(selection, recipes)
	assert favorites == []


def test_favorite_recipies_handles_empty_catalog(favorites):
	app.favorite_recipies("1", [])
	assert favorites == []


def test_view_favorites_numbers_recipes_in_order(recipes, favorites, capsys):
	app.favorite_recipies("2", recipes)
	app.favorite_recipies("1", recipes)
	app.view_favorites(favorites)

	assert capsys.readouterr().out.splitlines()[-2:] == [
		"1. Oatmeal (Breakfast)",
		"2. Berry Smoothie (Snack)",
	]


def test_view_favorites_handles_empty_list(capsys):
	app.view_favorites([])
	assert "No favorites found." in capsys.readouterr().out


@pytest.mark.parametrize("endpoint", [0, -1], ids=["first", "last"])
def test_get_random_meal_can_display_either_recipe(recipes, endpoint, monkeypatch):
	# Pick an endpoint of the actual range requested by the app.
	monkeypatch.setattr(app.random, "randrange", lambda *args: range(*args)[endpoint])
	displayed = []
	monkeypatch.setattr(app, "display_recipe", displayed.append)

	app.get_random_meal(recipes)
	assert displayed == [recipes[endpoint]]


def test_get_random_meal_displays_only_available_recipe(recipes, capsys):
	app.get_random_meal(recipes[:1])
	output = capsys.readouterr().out
	assert "Berry Smoothie" in output
	assert "1 cup Milk" in output


def test_get_random_meal_skips_empty_catalog(monkeypatch):
	displayed = []
	monkeypatch.setattr(app, "display_recipe", displayed.append)
	app.get_random_meal([])
	assert displayed == []


@pytest.fixture
def grocery_favorites():
	return [
		obj.favorite("Smoothie", "Snack", 2, 5, 0, [
			obj.ingredient("Milk", 1, "cup"),
			obj.ingredient("Berries", 0.5, "cup"),
		]),
		obj.favorite("Oatmeal", "Breakfast", 1, 2, 8, [
			obj.ingredient("Milk", 0.5, "cup"),
		]),
	]


def grocery_rows(capsys):
	lines = capsys.readouterr().out.strip().splitlines()
	assert lines[0] == "Grocery List"
	assert lines[2].split() == ["Name", "Qty", "Unit", "Count"]
	return [line.split() for line in lines[3:]]


def test_generate_grocery_list_sums_quantities_and_counts(grocery_favorites, capsys):
	app.generate_grocery_list(grocery_favorites)

	assert sorted(grocery_rows(capsys)) == [
		["Berries", "0.5", "cup", "1"],
		["Milk", "1.5", "cup", "2"],
	]
	milk = grocery_favorites[0].ingredients[0]
	assert milk.quantity == 1
	assert milk.count == 1


def test_generate_grocery_list_keeps_different_units_separate(grocery_favorites, capsys):
	grocery_favorites[1].ingredients[0].unit = "liter"
	app.generate_grocery_list(grocery_favorites)

	assert sorted(grocery_rows(capsys)) == [
		["Berries", "0.5", "cup", "1"],
		["Milk", "0.5", "liter", "1"],
		["Milk", "1", "cup", "1"],
	]


def test_generate_grocery_list_single_ingredient(grocery_favorites, capsys):
	app.generate_grocery_list(grocery_favorites[1:])
	assert grocery_rows(capsys) == [["Milk", "0.5", "cup", "1"]]


def test_generate_grocery_list_empty_favorites(capsys):
	app.generate_grocery_list([])
	assert grocery_rows(capsys) == []


def test_generate_grocery_list_no_ingredients(capsys):
	recipe = obj.favorite("Empty Recipe", "Lunch", 1, 0, 0, [])
	app.generate_grocery_list([recipe])
	assert grocery_rows(capsys) == []
