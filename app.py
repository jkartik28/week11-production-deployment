from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/health")
def health():
    return jsonify(status="OK")

@app.route("/")
def home():
    return jsonify(message="Production Ready App")

if __name__ == "__main__":
    app.run()
