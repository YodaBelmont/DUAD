from flask import Blueprint, request, jsonify
from models import Fruit
from repositories.fruit_repository import FruitRepository
from jwt_manager import JWTManager
from db import DbManager
from utils.decorator import auth_admin, auth_token

db_manager = DbManager()

db_manager.create_tables()
engine = db_manager.engine

fruit_bp = Blueprint("fruits", __name__)
fruit_repository = FruitRepository(engine)

jwt_manager = JWTManager()


@fruit_bp.route("/fruits",methods=["POST"])
@auth_token
@auth_admin
def insert_fruit(decoded):
    
    data = request.get_json()
    
    name = data.get("name")
    price = data.get("price")
    entry_date = data.get("entry_date")
    stock = data.get("stock")
    
    if name is None or price is None or entry_date is None or stock is None:
        return jsonify(error="Missing required fields"), 400
    
    new_fruit = fruit_repository.insert_fruit(name, price, entry_date, stock)
    
    return jsonify(new_register= new_fruit), 201


@fruit_bp.route("/fruits/<int:fruit_id>", methods=["DELETE"])
@auth_token
@auth_admin
def delete_fruit(decoded, fruit_id):
    deleted_fruit = fruit_repository.delete_fruit(fruit_id)

    if deleted_fruit is None:
        return jsonify(error="Fruit not found"), 404

    return jsonify(deleted_fruit= deleted_fruit), 200


@fruit_bp.route("/fruits")
@auth_token
@auth_admin
def get_fruits(decoded):
    fruits = fruit_repository.get_fruits()
    return jsonify(fruits= fruits), 200


@fruit_bp.route("/fruits/", methods=["PATCH"])
@auth_token
@auth_admin
def edit_fruit(decoded):
    data = request.get_json()
    
    fruit_id = data.get("id")
    
    if fruit_id is None:
        return jsonify(error="Missing fruit id value"), 400
    
    fruit = fruit_repository.edit_fruit(**data)
    return jsonify(fruit), 200