
from flask import Flask, request, jsonify
from jobfeed.feed import load, search

app = Flask(__name__)


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Job Feed API is running",
        "endpoints": {
            "jobs": "/jobs",
            "filter_by_city": "/jobs?city=Pune",
            "search_by_role": "/jobs?q=analyst",
            "combined_search": "/jobs?city=Pune&q=analyst"
        }
    })


@app.route("/jobs", methods=["GET"])
def get_jobs():
    try:
        jobs = load()

        city = request.args.get("city")
        role_contains = request.args.get("q")

        results = search(
            jobs,
            city=city,
            role_contains=role_contains
        )

        return jsonify(results), 200

    except FileNotFoundError:
        return jsonify({"error": "Job data file not found"}), 500

    except (ValueError, KeyError, TypeError) as error:
        app.logger.exception("Error processing job data")
        return jsonify({"error": "Unable to process job data"}), 500


if __name__ == "__main__":
    app.run(debug=False)
