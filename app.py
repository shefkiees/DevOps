
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
@app.route("/home")
def home():
    return "<h1>Welcome to DevOps Lab 1!</h1>"

@app.route("/health")
def health():
    return jsonify(status="healthy"), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
