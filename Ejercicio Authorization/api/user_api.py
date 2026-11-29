from flask import Blueprint, request, jsonify
from repositories.user_repository import UserRepository
from repositories.invoice_repository import InvoiceRepository
from jwt_manager import JWTManager
from db import DbManager



db_manager = DbManager()
db_manager.create_tables()
engine = db_manager.engine

user_bp = Blueprint("users", __name__)
user_repository = UserRepository(engine)
invoice_repository = InvoiceRepository(engine)

jwt_manager = JWTManager()


@user_bp.route("/liveness")
def liveness():
    return jsonify(message="Service is running")


@user_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json()
    
    name = data.get("name")
    email = data.get("email")
    password = data.get("password")
    role = data.get("role")
    
    if name is None or password is None or email is None:
        return jsonify(error="Missing required fields"), 400

    hashed_password = user_repository.generate_password(password)
    new_user = user_repository.create_user(name, email, hashed_password, role)
    access_token, refresh_token = jwt_manager.generate_tokens(new_user.id)

    return jsonify(access_token=access_token, refresh_token=refresh_token), 201


@user_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    name = data.get("name")
    password = data.get("password")

    if name is None or password is None:
        return jsonify(error="Name and password are required"), 400

    hashed_password = user_repository.generate_password(password)
    user = user_repository.get_by_credentials(name, hashed_password)
    if user is None:
        return jsonify(error="Invalid username or password"), 401

    access_token, refresh_token = jwt_manager.generate_tokens(user.id)
    return jsonify(access_token=access_token, refresh_token=refresh_token)


@user_bp.route("/me")
def me():
    token = request.headers.get("Authorization")
    if token is None:
        return jsonify(error="Missing Authorization header"), 401

    token = token.replace("Bearer ", "")
    decoded = jwt_manager.decode_token(token, "access")
    if decoded is None:
        return jsonify(error="Invalid or expired access token"), 401

    user = user_repository.get_by_id(decoded["id"])
    if user is None:
        return jsonify(error="User not found"), 404

    return jsonify(id=user.id, username=user.name)


@user_bp.route("/invoices")
def get_invoices():
    data = request.get_json()
    
    user_id = data.get("user_id")
    
    if not user_id:
        return jsonify(error="User id is required"), 400
    
    invoices = invoice_repository.get_invoices(user_id)
    return jsonify(invoices= invoices)



@user_bp.route("/refresh", methods=["POST"])
def refresh():
    data = request.get_json()
    refresh_token = data.get("refresh_token")

    if refresh_token is None:
        return jsonify(error="Refresh token is required"), 400

    decoded = jwt_manager.decode_token(refresh_token, "refresh")
    if decoded is None:
        return jsonify(error="Invalid or expired refresh token"), 401

    user = user_repository.get_by_id(decoded["id"])
    if user is None:
        return jsonify(error="User not found"), 404

    access_token, new_refresh_token = jwt_manager.generate_tokens(user.id)
    return jsonify(access_token=access_token, refresh_token=new_refresh_token)
