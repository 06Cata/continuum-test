from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def health_check():
    return jsonify({"status": "ok", "service": "continuum-test"})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8080)
