from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/posts", methods=["POST"])
def posts():
    data = request.get_json()
    return jsonify(data), 201

if __name__ == "__main__":
    app.run(port=5000)
