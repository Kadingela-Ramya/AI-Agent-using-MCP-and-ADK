from flask import Flask, request, jsonify
import json

app = Flask(__name__)

with open("data.json") as f:
    animals = json.load(f)

@app.route("/get_animal", methods=["POST"])
def get_animal():
    data = request.json
    name = data.get("name", "").lower()

    if name in animals:
        return jsonify(animals[name])
    else:
        return jsonify({"error": "Animal not found"}), 404

if __name__ == "__main__":
    print("MCP Server running on port 8081")
    app.run(port=8081)
