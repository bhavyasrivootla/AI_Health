from flask import Flask, request, jsonify

app = Flask(__name__)

latest_data = {
    "heart_rate": 0,
    "spo2": 0,
    "temperature": 0
}

@app.route("/update", methods=["POST"])
def update_data():
    global latest_data
    latest_data = request.json
    return jsonify({"status": "updated"})

@app.route("/data", methods=["GET"])
def get_data():
    return jsonify(latest_data)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)