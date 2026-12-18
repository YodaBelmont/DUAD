from functools import wraps
from flask import request, jsonify
from jwt_manager import JWTManager


jwt_manager = JWTManager()


def auth_token(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        token = request.headers.get("Authorization")

        if token is None:
            return jsonify(error="Missing Authorization header"), 401

        token = token.replace("Bearer ", "")
        decoded = jwt_manager.decode_token(token, "access")

        if decoded is None:
            return jsonify(error="Invalid or expired access token"), 401
        
        return func(*args, decoded=decoded, **kwargs)
    return wrapper


def auth_admin(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        decoded = kwargs.get("decoded")

        if decoded is None:
            return jsonify(error="Invalid or expired access token"), 401
        
        if decoded.get("role") != "admin":
            return jsonify(error="Access denied"), 403
        
        return func(*args, **kwargs)
    return wrapper


def check_token():
    token = request.headers.get("Authorization")
    if token is None:
        return "user"

    token = token.replace("Bearer ", "")
    decoded = jwt_manager.decode_token(token, "access")

    if decoded is None:
        return jsonify(error="Invalid or expired access token"), 401

    role = decoded.get("role")
    return role