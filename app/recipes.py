# this is the "app/recipes.py" file

# 1. IMPORTS AT THE TOP
from concurrent.futures import ThreadPoolExecutor
from difflib import get_close_matches
from functools import lru_cache

import requests

# 2. FOLLOWED BY ANY CONSTANTS

# TheMealDB free API. "1" is their public test key, so no sign-up is needed
BASE_URL = "https://www.themealdb.com/api/json/v1/1"

# some recipes list a country instead of a cuisine, like "France" instead of "French"
CUISINE_FIXES = {
    "France": "French",
    "India": "Indian",
    "Italy": "Italian",
    "Japan": "Japanese",
    "Spain": "Spanish",
    "Thailand": "Thai",
    "Mexico": "Mexican",
    "China": "Chinese",
}

# 3. FUNCTIONS


def fetch_meals(endpoint, params):
    """Fetches data from a TheMealDB endpoint.

    Params:
        endpoint (str) like "filter"
        params (dict) like {"i": "chicken"}

    Returns a list of meals. The API returns None when nothing matches, so we return an empty list instead.
    """
    request_url = f"{BASE_URL}/{endpoint}.php"
    response = requests.get(request_url, params=params, timeout=30)
    return response.json()["meals"] or []

@lru_cache  # saves the result after the first call, so we only download the list once
def fetch_ingredient_names():
    """Returns every ingredient name the API knows, like ["Chicken", "Garlic", ...]."""
    ingredients = fetch_meals("list", {"i": "list"})
    return [i["strIngredient"] for i in ingredients]


def to_api_name(text, names):
    """Matches what a user typed to a real API ingredient name. Returns None if nothing matches.

    Tries an exact match ("garlic" -> "Garlic"), then a partial match ("basmati" -> "Basmati Rice"),
    then a spelling fix ("chiken" -> "Chicken").
    """
    text = text.strip().lower()
    exact = [n for n in names if n.lower() == text]
    partial = [n for n in names if text in n.lower()]
    close = [n for n in names if get_close_matches(text, [n.lower()], cutoff=0.8)]
    return (exact or partial or close or [None])[0]


def find_variants(ingredient, names):
    """Returns an ingredient's variants, like "Chicken" -> ["Chicken", "Chicken Breast", "Chicken Thighs"].

    The API saves each variant separately, so searching only "Chicken" would miss most chicken recipes.
    """
    return [n for n in names if n.lower().startswith(ingredient.lower())]


@lru_cache  # saves each ingredient's results, so repeat searches are instant
def fetch_meals_for(ingredient_name):
    """Returns every meal that uses one exact API ingredient name, like "Chicken Breast"."""
    return fetch_meals("filter", {"i": ingredient_name.replace(" ", "_")})


def fetch_meals_with(ingredient, names):
    """Returns every meal that uses an ingredient or one of its variants (name, photo and id only)."""
    variants = find_variants(ingredient, names)

    # fetch all of the variants at the same time, instead of one after another
    with ThreadPoolExecutor() as executor:
        results = list(executor.map(fetch_meals_for, variants))

    meals = {}
    for variant_meals in results:
        for meal in variant_meals:
            meals[meal["idMeal"]] = meal  # using the id as the key removes duplicates
    return list(meals.values())


def get_matches(meal):
    return meal["matches"]


def rank_meals(meal_lists):
    """Combines the search results for each ingredient into one list, best matches first.

    Params:
        meal_lists (list) with one list of meals for each ingredient the user has

    Returns each meal once, with a "matches" count of how many of the user's ingredients it uses.
    If no meal uses ALL of the ingredients, the first results are the closest matches.
    """
    found = {}
    for meals in meal_lists:
        for meal in meals:
            meal_id = meal["idMeal"]
            if meal_id not in found:
                found[meal_id] = dict(meal)  # a copy, so we don't change the original
                found[meal_id]["matches"] = 0
            found[meal_id]["matches"] += 1
    return sorted(found.values(), key=get_matches, reverse=True)


def clean_cuisine(area):
    """Fixes a recipe's cuisine name, like "France" -> "French". Recipes with no cuisine become "Other"."""
    if not area:
        return "Other"
    return CUISINE_FIXES.get(area, area)


def clean_recipe(meal):
    """Adds two clean lists to a full recipe from the API:

    "ingredients" like ["225g Chorizo", ...] (the API stores them in 20 separate fields, mostly blank),
    and "steps", one for each line of the instructions.
    """
    meal["ingredients"] = []
    for n in range(1, 21):
        ingredient = (meal.get(f"strIngredient{n}") or "").strip()
        if ingredient:
            measure = (meal.get(f"strMeasure{n}") or "").strip()
            meal["ingredients"].append(f"{measure} {ingredient}".strip())

    meal["steps"] = []
    for line in (meal.get("strInstructions") or "").splitlines():
        if line.strip() and not line.lower().startswith("step"):
            meal["steps"].append(line.strip())
    return meal


def fetch_recipe(meal_id):
    """Returns the full, cleaned recipe for a meal id."""
    meal = fetch_meals("lookup", {"i": meal_id})[0]
    return clean_recipe(meal)


def fetch_random_recipe():
    """Returns a full, cleaned recipe picked at random."""
    meal = fetch_meals("random", {})[0]
    return clean_recipe(meal)


# 4. MAIN CONDITIONAL

if __name__ == "__main__":
    # ONLY RUN THE CODE BELOW
    # IF WE EXECUTE THIS FILE FROM THE COMMAND LINE
    # BUT NOT IF WE IMPORT FROM THIS FILE

    names = fetch_ingredient_names()

    fridge = input("What's in your fridge? (separate with commas): ") or "chicken, garlic"

    matched = [to_api_name(i, names) for i in fridge.split(",")]
    print("MATCHED TO:", matched)

    found = [m for m in matched if m]
    meals = rank_meals([fetch_meals_with(i, names) for i in found])

    for meal in meals[:10]:
        print(f"- {meal['strMeal']} (uses {meal['matches']} of {len(found)})")