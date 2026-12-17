## 1. Project Summary

Which three features did you choose?

What does each feature do in your final project?

**Response:**
- Recipe Management – Favorite Recipes: Allows users to add recipes to a favorites list and view them during the current session.
- Meal Planning – Random Meal Suggestion: Randomly selects and displays a recipe from the available recipes.
- Grocery / Calculations – Generate a Grocery List: Generates a grocery list from favorite recipes, combining matching ingredient quantities and tracking how many recipes use each ingredient.
---

## 2. Feature Challenge

Which feature was the most difficult to implement?

What specifically made it challenging?

**Response:**
Generating a grocery list was particularly challenging for me, i was fighting myself over how i wanted it implemented and if i wanted ingredients to be a list or a dictionary, ultimately i ended up with a list and it works as intended
---

## 3. Git Workflow

Identify one branch and one pull request that best represent your development process.

What work happened there, and why did you separate that work from `main`?

**Response:**
One branch I added was Feature/GenerateGroceryList, which was merged through pull request #8. This branch contained my grocery list implementation, automated testing, bug fixes, Docker setup, and GitHub Actions workflow. I separated this work from main because it followed the workflow I established for myself and allowed me to experiment with new functionality without affecting the stable version of my application.
---

## 4. Commit Quality

Identify one commit from your history that you think is especially good.

What makes it a useful commit?

**Response:**
a17df3cfce751f1c4d47675bf4517cfa2fde49f6 or Add application tests, GitHub Actions CI, and Docker support
it was a useful commit because it was the one that added all of my app.py pytests, added github actions, as well as docker support. perhaps i sould have seperated those out into their own commits but the pytests alone showed some bugs that needed to be fixed

---

## 5. Testing Confidence

Which test gives you the most confidence in your project?

Why?

**Response:**
test_favorite_recipies_rejects_invalid_selection() is the test that gives me the most confidence. because it is one of the tests that threw me an failed test and allowed me to figure out what part of my code i needed to fix and roughly how to do it
---

## 6. Testing Curveball

Your entire test suite passes, but a user reports that one of your features is broken.

How could both things be true?

**Response:**
A difference in dependency versions could cause the application to behave differently on another user's computer. Another possibility is that the user encountered an edge case I hadn't considered when testing. Having all 28 tests pass only means that the specific situations being tested worked correctly.
---

## 7. Regression

Describe one bug, mistake, or unintended behavior that your tests caught during development.

What test exposed it?

**Response:**
test_favorite_recipies_rejects_invalid_selection() caught a bug where my code was not handling incorrect inputs from the user, such as "abc" or "-1". I initially added a try/except statement to catch non-numeric inputs, but negative numbers still passed through because Python allows negative indexing. I then added a bounds check to ensure the selection was between 1 and the number of available recipes.
---

## 8. Docker

What problem does your Docker setup solve that `requirements.txt` alone does not?

**Response:**
`requirements.txt` only specifies which python packages need to be installed. and relies on the user to install them manually as well as having a compatible version of python. my docker setup uses python 3.13-slim, installes the required dependencies, copies project files, and runs the application all inside a container.
- this allows other developers to run the app in a consistent environment no matter which version of python they locally have installed.
---

## 9. Docker Curveball

Your project works correctly on your computer but fails inside Docker.

What are two things you would investigate first, and why?

**Response:**
The first thing I would investigate is my Dockerfile, specifically the working directory and the command used to launch the application. I actually encountered this issue during development when Docker attempted to run main.py instead of app.py. The second thing I would investigate is requirements.txt to make sure all required dependencies are listed and compatible with the Python version used inside the container.
---

## 10. Continuous Integration

Explain what happens from the moment you push a commit to GitHub until your GitHub Actions workflow finishes.

**Response:**
github actions detects the push, triggers the workflow i defined in my repo, and starts it in a fresh virtual machine (VM). this VM checks out my repo, sets up python, installes dependencies from `requirements.txt` and runs pytest. if all 28 tests pass and no other errors occur, the workflow finishes and displays a green checkmark. if a test fails it displays a red x and i can use its output to determine what went wrong.

---

## 11. CI Curveball

What does a green CI result prove about your project?

What does it **not** prove?

**Response:**
- it proves that all given tests pass inside the virtual machine.
- it does **not** prove that the application is completely bug free
---

## 12. AI-Assisted Development

Describe one AI suggestion you accepted or adapted during the project.

How did you verify that the suggestion was appropriate?

**Response:**
One suggestion I accepted from ChatGPT was implementing the __eq__() method in my ingredient class to compare ingredients by both their name and unit of measurement

i verified this by adding Turkey Taco Bowls and Black Bean Quesadillas to my favorites. Both recipes contained salsa and black beans, but the black beans used different measurements. resulting in two different instances of black beans on the grocery list. i also verified this through automated pytests.

---

## 13. AI Judgment

Describe one AI suggestion that you rejected, changed significantly, or would not trust without further verification.

Why?

**Response:**
ChatGPT initially suggested using a dictionary to store and combine ingredients when generating the grocery list. While the implementation worked, I decided against using it because I had already designed my application around lists of ingredient objects and wanted to understand how to implement the feature using my existing structure.
---

## 14. Security & Privacy

Identify one security or privacy risk you checked for in your project.

What did you do to reduce that risk?

**Response:**
One security risk I considered was outdated dependencies potentially containing known vulnerabilities. Dependabot notified me that a newer version of pytest was available, so I updated it from version 8.3.5 to 9.0.3. I also enabled CodeQL to help identify potential security issues within my source code.
---

## 15. Professional Handoff

Imagine another developer clones your repository tomorrow and you are unavailable to help them.

What parts of your repository would help them understand, run, test, and continue the project?

**Response:**
The README and requirements.txt are probably the most helpful parts of my project. The README explains the purpose of the application, its features, and how to install, run, and test it. The requirements file specifies the dependencies needed for testing. The Dockerfile provides a consistent environment for running the application, and the tests folder allows another developer to verify that any changes they make do not break existing tested functionality.
---

## 16. Final Self-Assessment

What part of the project are you most proud of?

If you had one additional week, what would you improve first and why?

**Response:**
- the part of the project i am most proud of is my work with generating a grocery list. it took me quite a while to make and wasnt something i ripped code from an older project for. it was frustrating to get my ideas into a form that worked but when it happened it was quite satisfying.

- if i had one additional week, i would improve my loading favorites function. in the way that i would introduce a saving function. i did not give myself the time to add it like i wanted, so if i had an additional week i would add it to have continuous use of a favorites list.