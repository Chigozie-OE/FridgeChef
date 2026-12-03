# this is the "web_app/routes/home_routes.py" file

from flask import Blueprint, render_template

from app.recipes import fetch_random_recipe

home_routes = Blueprint("home_routes", __name__)

@home_routes.route("/")
@home_routes.route("/home")
def index():
    print("HOME...")

    try:
        meal = fetch_random_recipe()  # a "tonight's pick" recipe for the home page
    except Exception as err:
        print('OOPS', err)
        meal = None  # the home page still works without it

    return render_template("home.html", meal=meal)