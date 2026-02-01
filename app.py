from flask import Flask, jsonify, request
from datetime import datetime, timedelta
import time

app = Flask(__name__)

# In-memory session tracking
# Format: {session_id: {"last_request": timestamp, "banned": bool, "request_count": int}}
sessions = {}

# Rate limit: 1 request per second
RATE_LIMIT_SECONDS = 1.0

# Mock user data
USERS = {
    1: {"id": 1, "name": "Alice Johnson", "email": "alice@example.com", "role": "Engineer"},
    2: {"id": 2, "name": "Bob Smith", "email": "bob@example.com", "role": "Designer"},
    3: {"id": 3, "name": "Carol White", "email": "carol@example.com", "role": "Manager"},
    4: {"id": 4, "name": "David Brown", "email": "david@example.com", "role": "Analyst"},
    5: {"id": 5, "name": "Eve Davis", "email": "eve@example.com", "role": "Developer"},
}

@app.route('/')
def index():
    return jsonify({
        "service": "User Profile API",
        "version": "1.0",
        "rate_limit": "1 request per second per session",
        "warning": "Exceeding rate limits will result in session ban",
        "endpoints": {
            "/users/<id>": "GET user by ID (requires X-Session-ID header)",
            "/reset/<session_id>": "POST to reset a banned session",
            "/status/<session_id>": "GET session status"
        }
    })

@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    # Get session ID from header
    session_id = request.headers.get('X-Session-ID')
    
    if not session_id:
        return jsonify({"error": "Missing X-Session-ID header"}), 400
    
    # Check if user exists
    if user_id not in USERS:
        return jsonify({"error": f"User {user_id} not found"}), 404
    
    # Initialize session if new
    if session_id not in sessions:
        sessions[session_id] = {
            "last_request": None,
            "banned": False,
            "request_count": 0
        }
    
    session = sessions[session_id]
    
    # Check if banned
    if session["banned"]:
        return jsonify({
            "error": "Account banned",
            "reason": "Rate limit exceeded",
            "message": "Your session has been banned for exceeding rate limits. Contact support or use /reset endpoint."
        }), 429
    
    # Check rate limit
    now = time.time()
    if session["last_request"] is not None:
        time_since_last = now - session["last_request"]
        if time_since_last < RATE_LIMIT_SECONDS:
            # BAN THE SESSION
            session["banned"] = True
            return jsonify({
                "error": "Rate limit exceeded - ACCOUNT BANNED",
                "reason": f"Requests must be at least {RATE_LIMIT_SECONDS}s apart",
                "time_since_last_request": round(time_since_last, 3),
                "message": "This session is now permanently banned."
            }), 429
    
    # Update session tracking
    session["last_request"] = now
    session["request_count"] += 1
    
    # Return user data
    user_data = USERS[user_id].copy()
    user_data["_meta"] = {
        "session_id": session_id,
        "request_count": session["request_count"],
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }
    
    return jsonify(user_data), 200

@app.route('/status/<session_id>', methods=['GET'])
def get_status(session_id):
    if session_id not in sessions:
        return jsonify({"session_id": session_id, "status": "unknown", "message": "No requests made yet"}), 200
    
    session = sessions[session_id]
    return jsonify({
        "session_id": session_id,
        "banned": session["banned"],
        "request_count": session["request_count"],
        "last_request": session["last_request"],
        "status": "banned" if session["banned"] else "active"
    }), 200

@app.route('/reset/<session_id>', methods=['POST'])
def reset_session(session_id):
    if session_id in sessions:
        old_status = sessions[session_id].copy()
        sessions[session_id] = {
            "last_request": None,
            "banned": False,
            "request_count": 0
        }
        return jsonify({
            "message": f"Session {session_id} reset successfully",
            "previous_status": old_status
        }), 200
    else:
        return jsonify({"message": f"Session {session_id} not found (nothing to reset)"}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
