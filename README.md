# CPS 310 Final Project
## Recipe & Meal Planner

A Python command-line application for the CPS 310 final project.
Browse recipes, search and filter recipes, maintain a list of favorites,
get random meal suggestions, and generate a grocery list based on
your favorite recipes.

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
| 8 | Generate a grocery list from favorite recipes, combining ingredient quantities with matching names and units and displaying how many recipes use each ingredient. |
| 9 | Exit the app. |

The app loads the title and data file paths from `config.json`. The included recipe catalog is in `recipes.json`, and `Favorites.json` supplies the favorites loaded at startup. Favorites added through the menu last until the app exits.

## Run Tests

The test suite contains 28 test cases covering recipe searches,
category filtering, configuration loading, favorites management,
random meal selection, and grocery list generation. Tests include
normal functionality, invalid input, boundary conditions, and
empty datasets.

```sh
python -m pytest -v
```
## Running with Docker

Docker must be installed and running.

From the repository directory, build the Docker image:

```bash
docker build -t recipe-app .
```

Run the application interactively:

```bash
docker run --rm -it recipe-app
```

The `-it` flags allow interaction with the command-line menu.
The `--rm` flag removes the container after the application exits.

## Continuous Integration

GitHub Actions automatically runs the pytest test suite on
configured repository events. Workflow results can be viewed
under the Actions tab of the GitHub repository.

## Security

Dependabot and CodeQL are configured through GitHub to help
identify vulnerable dependencies and potential security issues
within the source code.

## AI-Assisted Development

Information about AI usage, implementation decisions, and
verification can be found in [AI_USAGE.md](AI_USAGE.md).
