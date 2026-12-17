# CPS 310 Final Project Starter
## Recipe & Meal Planner

A Python command-line application for the CPS 310 final project. Browse recipes, keep a list of favorites during a session, or get a random meal suggestion.

## Setup

Run these commands from the repository directory. The app uses the Python standard library, and `requirements.txt` installs pytest for running the tests.

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

### macOS and Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python3 app.py
```

## Menu

| Option | Action |
| --- | --- |
| 1 | List all recipes with their categories and recipe numbers. |
| 2 | Search recipe names by partial match, ignoring case. |
| 3 | Filter by an exact category name, ignoring case. |
| 4 | View a recipe's servings, prep and cook times, and ingredient quantities. |
| 5 | Add a recipe to favorites using its number from option 1. Each recipe can be added once. |
| 6 | List favorite recipes. |
| 7 | Show the details of a randomly selected recipe. |
| 8 | Generate a grocery list. This option is a placeholder. |
| 9 | Exit the app. |

The app loads the title and data file paths from `config.json`. The included recipe catalog is in `recipes.json`, and `Favorites.json` supplies the favorites loaded at startup. Favorites added through the menu last until the app exits.

## Run Tests

The tests cover recipe search, category filtering, and loading recipes, configuration, and favorites from JSON.

With the virtual environment active, run the following command from the repository directory.

```sh
python -m pytest -v
```
