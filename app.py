
from flask import Flask, request, jsonify
from pathlib import Path
from jobfeed.feed import load, search

app = Flask(__name__)

DATA_PATH = Path(__file__).resolve().parent / "data" / "jobs.json"
jobs = load(DATA_PATH)


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Beep Job Feed API",
        "endpoint": "/jobs",
        "example": "/jobs?city=Pune&q=analyst"
    })


@app.route("/jobs", methods=["GET"])
def get_jobs():
    city = request.args.get("city")
    role = request.args.get("q")
    fresher = request.args.get("fresher_only", "true").strip().lower()

    if fresher not in ("true", "false"):
        return jsonify({
            "error": "fresher_only must be true or false"
        }), 400

    results = search(
        jobs,
        city=city,
        role_contains=role,
        fresher_only=(fresher == "true")
    )

    return jsonify(results)


if __name__ == "__main__":
    app.run(debug=True)
