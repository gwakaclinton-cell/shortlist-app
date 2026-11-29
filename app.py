from flask import Flask, render_template, request, jsonify
from logic import decide

app = Flask(__name__)

FIELDS = ("accredited", "case", "fourgl")


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/decide", methods=["POST"])
def api_decide():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify(error="Send JSON with accredited, case and fourgl"), 400

    for field in FIELDS:
        if field not in data:
            return jsonify(error=f"Missing field: {field}"), 400
        if not isinstance(data[field], bool):
            return jsonify(error=f"{field} must be true or false"), 400

    result = decide(data["accredited"], data["case"], data["fourgl"])
    return jsonify(result=result)


if __name__ == "__main__":
    app.run(debug=True)