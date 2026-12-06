from functools import wraps
from flask import request, jsonify
from jwt_manager import JWTManager

jwt_manager = JWTManager()

def auth_user(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        token = request.headers.get("Authorization")

        if token is None:
            return jsonify(error="Missing Authorization header"), 401

        token = token.replace("Bearer ", "")
        decoded = jwt_manager.decode_token(token, "access")

        if decoded is None:
            return jsonify(error="Invalid or expired access token"), 401
        
        result = func(*args, decoded=decoded, **kwargs)
        
        return result
    return wrapper