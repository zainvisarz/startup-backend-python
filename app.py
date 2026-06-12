# Import Flask tools
# Flask helps us create backend routes
from flask import Flask, jsonify, request

# Import CORS
# CORS lets frontend connect with backend
from flask_cors import CORS

# Import SocketIO
# SocketIO helps us use WebSockets
from flask_socketio import SocketIO, emit

# Import TinyDB
# TinyDB stores data in db.json
from tinydb import TinyDB, Query

# Import uuid
# uuid creates unique ids
import uuid

# Create Flask app
app = Flask(__name__)

# Enable CORS
CORS(app)

# Create WebSocket server
socketio = SocketIO(app, cors_allowed_origins="*")

# Create TinyDB database
db = TinyDB("db.json")

# Create tables
users_table = db.table("users")
messages_table = db.table("messages")

# Create query objects
User = Query()
Message = Query()

# Home route
# Checks if backend is running
@app.route("/", methods=["GET"])
def home():
    return "Backend is running with TinyDB and WebSockets"

# Test database route
# Checks if TinyDB is working
@app.route("/test-db", methods=["GET"])
def test_db():
    return jsonify({
        "message": "TinyDB connected successfully",
        "database": "db.json"
    })

# CREATE message
# Saves a message from contact page
@app.route("/message", methods=["POST"])
def create_message():
    data = request.json

    message = {
        "id": str(uuid.uuid4()),
        "user_id": data.get("user_id"),
        "name": data.get("name"),
        "email": data.get("email"),
        "message": data.get("message")
    }

    messages_table.insert(message)

    return jsonify({
        "message": "Message created successfully",
        "id": message["id"]
    })

# READ messages by user id
# Shows messages of one user
@app.route("/message/<user_id>", methods=["GET"])
def get_messages(user_id):
    messages = messages_table.search(Message.user_id == user_id)
    return jsonify(messages)

# UPDATE message using normal API
# This is the route given in the assignment
@app.route("/notes/<message_id>", methods=["PUT"])
def update_message(message_id):
    data = request.json

    messages_table.update({
        "name": data.get("name"),
        "email": data.get("email"),
        "message": data.get("message")
    }, Message.id == message_id)

    return jsonify({
        "message": "Message updated successfully"
    })

# DELETE message
@app.route("/message/<message_id>", methods=["DELETE"])
def delete_message(message_id):
    messages_table.remove(Message.id == message_id)

    return jsonify({
        "message": "Message deleted successfully"
    })

# CREATE user
# Registers a new user
@app.route("/auth/register", methods=["POST"])
def register_user():
    data = request.json

    existing_user = users_table.search(User.email == data.get("email"))

    if existing_user:
        return jsonify({
            "error": "User already exists"
        }), 400

    user = {
        "id": str(uuid.uuid4()),
        "name": data.get("name"),
        "email": data.get("email"),
        "password": data.get("password"),
        "bio": data.get("bio"),
        "gender": data.get("gender")
    }

    users_table.insert(user)

    return jsonify({
        "message": "User registered successfully",
        "id": user["id"]
    })

# LOGIN user
@app.route("/auth/login", methods=["POST"])
def login_user():
    data = request.json

    user = users_table.search(
        (User.email == data.get("email")) &
        (User.password == data.get("password"))
    )

    if user:
        return jsonify({
            "message": "Login successful",
            "user": user[0]
        })

    return jsonify({
        "error": "Invalid email or password"
    }), 401

# READ user
@app.route("/auth/<user_id>", methods=["GET"])
def get_user(user_id):
    user = users_table.search(User.id == user_id)

    if user:
        return jsonify(user[0])

    return jsonify({
        "error": "User not found"
    }), 404

# UPDATE user
@app.route("/auth/<user_id>", methods=["PUT"])
def update_user(user_id):
    data = request.json

    users_table.update({
        "name": data.get("name"),
        "email": data.get("email"),
        "password": data.get("password"),
        "bio": data.get("bio"),
        "gender": data.get("gender")
    }, User.id == user_id)

    return jsonify({
        "message": "User updated successfully"
    })

# DELETE user
@app.route("/auth/<user_id>", methods=["DELETE"])
def delete_user(user_id):
    users_table.remove(User.id == user_id)

    return jsonify({
        "message": "User deleted successfully"
    })

# WebSocket connection
# This runs when a client connects
@socketio.on("connect")
def handle_connect():
    print("Client connected")
    emit("server_message", {
        "message": "Connected to WebSocket server"
    })

# WebSocket update message
# This updates a message without using PUT route
@socketio.on("update_message")
def handle_update_message(data):
    message_id = data.get("id")
    new_message = data.get("message")

    messages_table.update({
        "message": new_message
    }, Message.id == message_id)

    emit("message_updated", {
        "message": "Message updated using WebSocket",
        "id": message_id,
        "new_message": new_message
    })

# Start backend server with WebSockets
if __name__ == "__main__":
    socketio.run(app, host="0.0.0.0", port=5000, debug=True)