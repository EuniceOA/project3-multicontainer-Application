from flask import Flask, render_template
import os
import requests

app = Flask(__name__)

BACKEND_URL = os.getenv("BACKEND_URL", "http://backend:5000")

@app.get("/")
def home():
    joke_text = "Click the button to get a joke!"
    return render_template("index.html", joke=joke_text)

@app.get("/new-joke")
def new_joke():
    r = requests.get(f"{BACKEND_URL}/joke", timeout=5)
    r.raise_for_status()
    joke_text = r.json().get("joke", "No joke received.")
    return render_template("index.html", joke=joke_text)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
