from flask import Flask, jsonify, request

app = Flask(__name__)
app.config["PROPAGATE_EXCEPTIONS"] = False


@app.route("/", methods=["GET"])
def home():
    return "Flask Microservice is Running Successfully!"


@app.route("/test", methods=["GET"])
def test():
    return "API Test Successful! Flask is Ready."


@app.route("/add", methods=["GET", "POST"])
def add_numbers():
    try:
        if request.method == "GET":
            num1 = float(request.args.get("num1"))
            num2 = float(request.args.get("num2"))
        else:
            data = request.get_json(silent=True)
            num1 = float(data["num1"])
            num2 = float(data["num2"])
    except (TypeError, ValueError, KeyError):
        return jsonify(error="Please provide valid num1 and num2."), 400

    return jsonify(num1=num1, num2=num2, result=num1 + num2)


@app.errorhandler(500)
def internal_server_error(_error):
    return jsonify(error="An unexpected error occurred."), 500


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
