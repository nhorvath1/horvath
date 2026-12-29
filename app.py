from datetime import datetime
import json
from pathlib import Path

from flask import Flask, render_template

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "site.json"


def load_site_data() -> dict:
    with DATA_PATH.open("r", encoding="utf-8") as handle:
        return json.load(handle)


app = Flask(__name__)
app.config["FREEZER_RELATIVE_URLS"] = True
app.config["FREEZER_DESTINATION"] = str(BASE_DIR / "build")


@app.context_processor
def inject_site_globals() -> dict:
    return {
        "site": load_site_data(),
        "current_year": datetime.now().year,
    }


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/404.html")
def not_found_page():
    return render_template("404.html")


@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True)
