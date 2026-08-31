from flask import Flask, request, redirect, render_template_string
import os

app = Flask(__name__)

APP_NAME = os.getenv("APP_NAME", "Secure Notes")
APP_ENV = os.getenv("APP_ENV", "development")

ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "admin")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "password")

DATA_DIR = os.getenv("DATA_DIR", "/data")
NOTES_FILE = os.path.join(DATA_DIR, "notes.txt")

os.makedirs(DATA_DIR, exist_ok=True)


HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>{{ app_name }}</title>
</head>

<body>

<h1>{{ app_name }}</h1>

<p>
Environment: <b>{{ app_env }}</b>
</p>

<hr>

<h2>Add Note</h2>

<form method="POST" action="/add">

<input
type="text"
name="note"
placeholder="Enter your note"
required>

<button type="submit">
Add Note
</button>

</form>

<hr>

<h2>Saved Notes</h2>

{% if notes %}
<ul>

{% for note in notes %}

<li>{{ note }}</li>

{% endfor %}

</ul>

{% else %}

<p>No notes available.</p>

{% endif %}

<hr>

<p>Application is running successfully in Kubernetes.</p>

</body>
</html>
"""


def read_notes():

    if not os.path.exists(NOTES_FILE):
        return []

    with open(NOTES_FILE, "r") as file:
        return file.read().splitlines()


@app.route("/")
def home():

    notes = read_notes()

    return render_template_string(
        HTML_TEMPLATE,
        app_name=APP_NAME,
        app_env=APP_ENV,
        notes=notes
    )


@app.route("/add", methods=["POST"])
def add_note():

    note = request.form.get("note")

    if note:

        with open(NOTES_FILE, "a") as file:
            file.write(note + "\n")

    return redirect("/")


@app.route("/health")
def health():

    return {
        "status": "healthy",
        "application": APP_NAME,
        "environment": APP_ENV
    }


@app.route("/config")
def config():

    return {
        "app_name": APP_NAME,
        "environment": APP_ENV,
        "admin_username": ADMIN_USERNAME
    }


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000
    )