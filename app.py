from flask import Flask, jsonify
import logging

app = Flask(__name__)

logging.basicConfig(level=logging.INFO)

@app.route("/")
def home():
    app.logger.info("Home endpoint was called")
    return jsonify(message="Hello from CI/CD pipeline Demo App")


@app.route("/health")
def health():
    return jsonify(status="OK")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)