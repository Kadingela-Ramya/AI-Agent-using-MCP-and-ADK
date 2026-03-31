from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

MCP_URL = "http://localhost:8081/get_animal"

def call_mcp(animal_name):
    try:
        res = requests.post(MCP_URL, json={"name": animal_name})
        return res.json()
    except Exception as e:
        return {"error": str(e)}

@app.route("/ask", methods=["POST"])
def ask():
    user_input = request.json.get("question", "").lower()

    if "lion" in user_input:
        animal = "lion"
    elif "elephant" in user_input:
        animal = "elephant"
    elif "tiger" in user_input:
        animal = "tiger"
    else:
        return jsonify({"answer": "I only know about lion, elephant, and tiger."})

    data = call_mcp(animal)

    if "error" in data:
        return jsonify({"answer": "Could not fetch data"})

    answer = f"""Animal: {data['name']}
Diet: {data['diet']}
Lifespan: {data['lifespan']}
Habitat: {data['habitat']}"""

    return jsonify({"answer": answer})

if __name__ == "__main__":
    print("Agent running on port 8080")
    app.run(port=8080)
