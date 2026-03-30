from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "Proste API dziala poprawnie",
        "author": os.getenv("APP_AUTHOR", "brak autora")
    })

@app.route("/status")
def status():
    return jsonify({
        "status": "ok"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
