# this is the "conftest.py" file

#
# SAMPLE DATA (copied from real API responses, so most tests don't need the internet)
#

SAMPLE_NAMES = ["Chicken", "Chicken Breast", "Garlic", "Basmati Rice", "Onion"]

CHICKEN_MEALS = [
    {"idMeal": "52940", "strMeal": "Brown Stew Chicken", "strArea": "Jamaican"},
    {"idMeal": "53161", "strMeal": "Chicken & chorizo rice pot", "strArea": "Spanish"},
    {"idMeal": "52806", "strMeal": "Tandoori chicken", "strArea": "India"},
]

GARLIC_MEALS = [
    {"idMeal": "53161", "strMeal": "Chicken & chorizo rice pot", "strArea": "Spanish"},
    {"idMeal": "52772", "strMeal": "Teriyaki Chicken Casserole", "strArea": "Japanese"},
]

SAMPLE_MEAL = {
    "idMeal": "53161",
    "strMeal": "Chicken & chorizo rice pot",
    "strInstructions": "Step 1\r\nBrown the chicken.\r\n\r\nStep 2\r\nAdd the rice and cook.",
    "strIngredient1": "Chicken", "strMeasure1": "1 whole",
    "strIngredient2": "Chorizo", "strMeasure2": "225g",
    "strIngredient3": "Parsley", "strMeasure3": "",
    "strIngredient4": " ", "strMeasure4": " ",
    "strIngredient5": None, "strMeasure5": None,
}