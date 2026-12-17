# AI usage in the CPS 310 Recipe & Meal Planner

I used ChatGPT to debug the grocery list feature, compare ways to track ingredients, and review the output against the recipe data. ChatGPT also helped me format the output with f-strings and draft this document. I used Codex to write and run pytest tests for the three features I added.

## What I accepted, changed, and rejected

My first attempt at generating the grocery list raised an `AttributeError`. I was trying to access the ingredients directly from the list of favorites. ChatGPT helped me trace how I had stored the data. Each favorite has its own list of ingredients, so I needed to go through each favorite and then each ingredient in that recipe.

ChatGPT suggested a complete implementation that used a dictionary to total quantities by ingredient name and unit. I tried it and it worked, but I wanted to keep using my list of ingredient objects and track how many recipes used each ingredient. I kept the idea of adding the quantities together and kept a separate `count` attribute. Two recipes that use 1.5 lb and 0.75 lb of chicken breast have a count of 2, but the amount I need to buy is 2.25 lb. The count alone wouldn't tell me that.

I used ChatGPT's examples of `__eq__()` and `list.index()` to find a matching ingredient and update its quantity and count. I considered comparing ingredients by name alone. That would have combined a can of black beans with a cup of black beans, so I chose to compare both the name and unit.

## How I checked the results

I added recipes 1, 2, 3, 5, and 8 to my favorites in stages and ran the grocery list option between additions. I compared the terminal output with the quantities in the recipe file.

| Ingredient | Quantities in the recipes | Grocery list output | Recipe count |
| --- | --- | --- | --- |
| Chicken breast | 1.5 lb + 0.75 lb | 2.25 lb | 2 |
| Salsa | 1 cup + 0.5 cup | 1.5 cup | 2 |
| Tortillas | 2 whole + 2 whole | 4 whole | 2 |
| Black beans | 1 can and 1 cup | Separate rows for 1 can and 1 cup | 1 per row |

The most useful check was adding Black Bean Quesadillas after Turkey Taco Bowls. Both recipes use salsa and black beans. In the same run, I could see that the program combined the salsa and kept the two measurements of black beans separate. I also checked that the chicken breast total stayed at 2.25 lb when I generated the list again after adding the quesadillas.

## What the automated tests caught

I asked Codex to write tests for favorites, random meal suggestions, and grocery list generation without changing my application code. Codex wrote 19 test cases in `test_app.py` and moved both test files into the `tests/` folder. It also added an empty `__init__.py` so pytest could find my application modules.

The tests use pytest fixtures to give each test its own sample data and `capsys` to check what the app prints. For the random meal tests, Codex used `monkeypatch` to pick the first or last number in the range I gave `randrange()`. That made it possible to check whether the last recipe could ever come up without having to run the program over and over.

When Codex first ran the full suite, 20 tests passed and 8 failed. Six of the failures involved adding favorites. Typing `0` actually added the last recipe because I subtracted 1 from the selection and Python treated `-1` as the last index. Blank input, letters, and numbers past the end of the list caused the program to crash.

The other two failures came from my use of `randrange(1, len(recipes))`. I had overlooked that `randrange()` leaves out the upper limit. With two recipes, I could only get the first one. With one recipe, there were no numbers to choose from.

Codex explained the failures and left the tests in place. I added a check for invalid selections before looking up a recipe and changed the upper limit to `len(recipes) + 1`. When Codex ran the suite again, all 28 tests passed.
