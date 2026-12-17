from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def index():
    return jsonify({"servicio": "ci-cd-nivel-2", "estado": "ok"}), 200


@app.route("/suma/<int:a>/<int:b>")
def suma(a, b):
    return jsonify({"resultado": a + b}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
