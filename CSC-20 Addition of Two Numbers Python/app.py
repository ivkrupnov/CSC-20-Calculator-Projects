"""Flask JSON microservice for Iteration 3.

Setup and run from the repository root:
    cd "CSC-20 Addition of Two Numbers Python"
    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    python app.py

Test from a second Terminal window while the server is running:
    curl http://127.0.0.1:5000/
    curl http://127.0.0.1:5000/test
    curl "http://127.0.0.1:5000/add?num1=10&num2=20"
    curl -X POST http://127.0.0.1:5000/add -H "Content-Type: application/json" -d '{"num1":10,"num2":20}'
"""

from flask import Flask, jsonify, request

# Create the web app. Keep unexpected errors as HTTP responses so the JSON 500 handler runs.
app = Flask(__name__)
app.config["PROPAGATE_EXCEPTIONS"] = False


# A quick browser check that confirms the local service is running.
@app.route("/", methods=["GET"])
def home():
    return "Flask Microservice is Running Successfully!"


# A separate status route for the assignment's API test.
@app.route("/test", methods=["GET"])
def test():
    return "API Test Successful! Flask is Ready."


# Accept two numbers from a URL query string (GET) or a JSON body (POST).
@app.route("/add", methods=["GET", "POST"])
def add_numbers():
    try:
        if request.method == "GET":
            # Example: /add?num1=10&num2=20
            num1 = float(request.args.get("num1"))
            num2 = float(request.args.get("num2"))
        else:
            # Example JSON body: {"num1": 10, "num2": 20}
            data = request.get_json(silent=True)
            num1 = float(data["num1"])
            num2 = float(data["num2"])
    except (TypeError, ValueError, KeyError):
        # Missing fields, invalid JSON, and non-numeric values are client errors.
        return jsonify(error="Please provide valid num1 and num2."), 400

    # Return both inputs and their sum as a JSON response.
    return jsonify(num1=num1, num2=num2, result=num1 + num2)


# Keep unexpected server failures in the JSON format used by this API.
@app.errorhandler(500)
def internal_server_error(_error):
    return jsonify(error="An unexpected error occurred."), 500


if __name__ == "__main__":
    # Start the local service at http://127.0.0.1:5000 for the tests above.
    app.run(host="127.0.0.1", port=5000, debug=True)
