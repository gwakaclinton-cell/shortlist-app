from flask import Flask, render_template, request, jsonify
from logic import decide

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/decide", methods=["POST"])
def api_decide():
    data = request.get_json()
    result = decide(data["accredited"], data["case"], data["fourgl"])
    return jsonify(result=result)

if __name__ == "__main__":
    app.run(debug=True)