from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory user storage
users = {}   # Structure: {id: {"id": id, "name": "", "email": ""}}


# ---------------------- GET ALL USERS ----------------------
@app.route("/users", methods=["GET"])
def get_users():
    return jsonify(list(users.values())), 200


# ---------------------- GET SINGLE USER ----------------------
@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404
    return jsonify(users[user_id]), 200


# ---------------------- CREATE USER ----------------------
@app.route("/users", methods=["POST"])
def create_user():
    data = request.json

    if not data or "name" not in data or "email" not in data:
        return jsonify({"error": "Invalid JSON input"}), 400

    new_id = max(users.keys(), default=0) + 1

    users[new_id] = {
        "id": new_id,
        "name": data["name"],
        "email": data["email"]
    }

    return jsonify(users[new_id]), 201


# ---------------------- UPDATE USER ----------------------
@app.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404

    data = request.json
    if not data:
        return jsonify({"error": "Invalid JSON input"}), 400

    users[user_id].update(data)

    return jsonify(users[user_id]), 200


# ---------------------- DELETE USER ----------------------
@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404

    deleted_user = users.pop(user_id)
    return jsonify(deleted_user), 200


# ---------------------- RUN APP ----------------------
if __name__ == "__main__":
    app.run(debug=True)
