# this is the "test/recipes_test.py" file

from app.recipes import (to_api_name, find_variants, rank_meals, clean_recipe,
                         clean_cuisine, fetch_ingredient_names, fetch_meals_with, fetch_recipe)

from conftest import SAMPLE_NAMES, CHICKEN_MEALS, GARLIC_MEALS, SAMPLE_MEAL


def test_ingredient_matching():
    assert to_api_name("Chicken ", SAMPLE_NAMES) == "Chicken"  # exact match beats "Chicken Breast"
    assert to_api_name("basmati", SAMPLE_NAMES) == "Basmati Rice"  # partial match
    assert to_api_name("chiken", SAMPLE_NAMES) == "Chicken"  # spelling fix
    assert to_api_name("pizza", SAMPLE_NAMES) is None  # not found


def test_variants():
    assert find_variants("Chicken", SAMPLE_NAMES) == ["Chicken", "Chicken Breast"]
    assert find_variants("Garlic", SAMPLE_NAMES) == ["Garlic"]


def test_ranking():
    meals = rank_meals([CHICKEN_MEALS, GARLIC_MEALS])

    # the only meal with chicken AND garlic comes first
    assert meals[0]["strMeal"] == "Chicken & chorizo rice pot"
    assert meals[0]["matches"] == 2

    # then the closest matches, each meal only once
    assert len(meals) == 4
    assert [meal["matches"] for meal in meals[1:]] == [1, 1, 1]

    assert rank_meals([]) == []


def test_recipe_cleaning():
    meal = clean_recipe(dict(SAMPLE_MEAL))
    assert meal["ingredients"] == ["1 whole Chicken", "225g Chorizo", "Parsley"]  # blank fields skipped
    assert meal["steps"] == ["Brown the chicken.", "Add the rice and cook."]  # "Step 1" lines skipped


def test_clean_cuisine():
    assert clean_cuisine("France") == "French"
    assert clean_cuisine("Japan") == "Japanese"
    assert clean_cuisine("Italian") == "Italian"
    assert clean_cuisine("") == "Other"
    assert clean_cuisine(None) == "Other"


def test_data_fetching():
    # these use the real API (like our stocks test), so keep them few

    names = fetch_ingredient_names()
    assert "Chicken" in names
    assert len(names) >= 500

    meals = fetch_meals_with("Chicken", names)
    assert len(meals) >= 20  # more than plain "Chicken" alone, thanks to the variants

    meal = fetch_recipe("52772")
    assert meal["strMeal"] == "Teriyaki Chicken Casserole"
    assert len(meal["ingredients"]) > 0