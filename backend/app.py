from flask import Flask, jsonify
import random

app = Flask(__name__)

JOKES = [
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "I told my computer I needed a break… it said 'No problem — I’ll go to sleep.'",
    "Why did the developer go broke? Because he used up all his cache.",
    "A SQL query walks into a bar, walks up to two tables and asks: 'Can I join you?'",
    "There are 10 types of people in the world: those who understand binary and those who don’t."
]

@app.get("/joke")
def joke():
    return jsonify({"joke": random.choice(JOKES)})

@app.get("/health")
def health():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
