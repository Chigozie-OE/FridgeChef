# FridgeChef

Type in the ingredients you already have, and FridgeChef shows you real meals you can make with them, with photos, ingredients, step-by-step instructions and a video when available.

By Chigozie Oge-Evans and Aryana Furbush-Brewer.

![Tests](https://github.com/Chigozie-OE/fridgechef/actions/workflows/python-app.yml/badge.svg)

## Live Demo

https://fridgechef-iozc.onrender.com

## Features

  + Search by any number of ingredients, separated by commas.
  + Forgiving search: small typos ("chiken"), partial names ("basmati") and ingredient variants ("chicken" also finds "Chicken Breast" and "Chicken Thighs").
  + Closest matches: results are grouped by how many of your ingredients each recipe uses, best matches first.
  + "Tonight's Pick" random recipe and one-click popular ingredients on the home page.
  + Full recipe pages with a photo, ingredients, step-by-step instructions and a video link.
  + A random recipe button.
  + Fast searches: API results are cached, and ingredient variants are fetched in parallel.

Recipe data comes from the free [TheMealDB API](https://www.themealdb.com/api.php). Our investigation notebook is in the [notebooks](notebooks/FridgeChef_Investigation.ipynb) folder.

## Prerequisites

Install python version 3.x (for example using Anaconda).

## Setup

1. Clone [the repo](https://github.com/Chigozie-OE/fridgechef) from GitHub, and put it somewhere (like your Desktop).
2. Navigate to the local repo from the command line (for example if on your desktop):

```sh
cd ~/Desktop/fridgechef
```

3. Create a new Anaconda virtual environment called "fridgechef-env" (first time only):

```sh
conda create -n fridgechef-env python=3.11
```

4. Activate the virtual environment as necessary (every time you come back to the project):

```sh
conda activate fridgechef-env
```

5. Install package dependencies:

```sh
python -m pip install -r requirements.txt
```

## Configuration

TheMealDB's free API doesn't need an API key.

Optionally, create a local ".env" file to set a secret key for the web app. The ".env" file is listed in ".gitignore", so it is never uploaded to GitHub:

```sh
# this is the ".env" file...

SECRET_KEY="______________"
```

## Usage

### Command Line App

Search for recipes from the command line:

```sh
python -m app.recipes
```

### Web App

To run the web app:

```sh
FLASK_APP=web_app flask run --port 8080
```

Then visit http://127.0.0.1:8080 in your browser.

> NOTE: on a Mac, avoid port 5000 and "localhost", because AirPlay Receiver uses port 5000 and can show a "403 Access Denied" page.

To stop the local web server while it is running, press "control+c" from the terminal.

## Testing

To run tests:

```sh
python -m pytest
```

Most tests use saved sample data (see "conftest.py"), so they don't need the internet. One test ("test_data_fetching") checks the real API.

Tests also run automatically on GitHub Actions whenever code is pushed.

## Deployment

The web app is deployed to [Render](https://render.com) with these settings:

  + Build Command: `pip install -r requirements.txt`
  + Start Command: `gunicorn "web_app:create_app()"`
  + Environment Variables: `SECRET_KEY`, and `PYTHON_VERSION` set to `3.11.9`

## [License](/LICENSE.md)