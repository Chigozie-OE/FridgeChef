# this is the "web_app/routes/recipe_routes.py" file

from flask import Blueprint, request, render_template, redirect, flash

from app.recipes import (clean_cuisine, fetch_ingredient_names, to_api_name, fetch_meals_with, rank_meals,
                         fetch_recipe, fetch_random_recipe)

recipe_routes = Blueprint("recipe_routes", __name__)

# /recipes/results? ingredients=chicken,garlic
@recipe_routes.route("/recipes/results", methods=["GET", "POST"])
def recipe_results():
    print("RECIPE RESULTS...")

    if request.method == "POST":
        # for data sent via POST request, form inputs are in request.form:
        request_data = dict(request.form)
        print("FORM DATA:", request_data)
    else:
        # for data sent via GET request, url params are in request.args
        request_data = dict(request.args)
        print("URL PARAMS:", request_data)

    fridge = request_data.get("ingredients") or "chicken, garlic"
    typed = [t.strip() for t in fridge.split(",") if t.strip()]

    try:
        names = fetch_ingredient_names()
        matched = [to_api_name(t, names) for t in typed]
        found = [m for m in matched if m]
        skipped = [t for t, m in zip(typed, matched) if not m]

        if not found:
            flash("We couldn't find any of those ingredients. Please try again!", "danger")
            return redirect("/")

        meals = rank_meals([fetch_meals_with(i, names) for i in found])

        # CUISINE FILTER
        for meal in meals:
            meal["cuisine"] = clean_cuisine(meal.get("strArea"))
        cuisines = sorted(list(set([meal["cuisine"] for meal in meals])))
        cuisine = request_data.get("cuisine")
        if cuisine:
            meals = [meal for meal in meals if meal["cuisine"] == cuisine]

        return render_template("recipe_results.html",
            fridge=fridge,
            found=found,
            skipped=skipped,
            meals=meals[:30],
            cuisines=cuisines,
            cuisine=cuisine
        )
    except Exception as err:
        print('OOPS', err)

        flash("Recipe Data Error. Please try again!", "danger")
        return redirect("/")


@recipe_routes.route("/recipes/random")
def random_recipe():
    print("RANDOM RECIPE...")

    try:
        meal = fetch_random_recipe()
        return render_template("recipe.html", meal=meal)
    except Exception as err:
        print('OOPS', err)

        flash("Recipe Data Error. Please try again!", "danger")
        return redirect("/")


# /recipes/52772
@recipe_routes.route("/recipes/<meal_id>")
def recipe(meal_id):
    print("RECIPE...", meal_id)

    try:
        meal = fetch_recipe(meal_id)
        return render_template("recipe.html", meal=meal)
    except Exception as err:
        print('OOPS', err)

        flash("Recipe Data Error. Please try again!", "danger")
        return redirect("/")