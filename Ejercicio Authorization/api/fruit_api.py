from sqlalchemy.exc import IntegrityError, SQLAlchemyError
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
    try:
        fruit = fruit_repository.get_by_id(fruit_id)
        
        if fruit is None:
            return jsonify(error="Fruit not found"), 404
        
        fruit_repository.delete_fruit(fruit_id)
        return jsonify(message="Fruit deleted"), 200
    except IntegrityError:
        return jsonify(error= "Cannot delete fruit due to related records"), 409
    except Exception:
        return jsonify(error="Internal server error"), 500


@fruit_bp.route("/fruits")
@auth_token
@auth_admin
def get_fruits(decoded):
    fruits = fruit_repository.get_fruits()
    return jsonify(fruits= fruits), 200


@fruit_bp.route("/fruits/<int:fruit_id>")
@auth_token
@auth_admin
def get_by_id(decoded, fruit_id):
    try:
        fruit = fruit_repository.get_by_id(fruit_id)
        
        if fruit is None:
            return jsonify(error="Fruit not found"), 404
        return jsonify(fruit= fruit), 200
    except Exception as error:
        print(error)
        return jsonify(error="Internal Server Error"), 500 


@fruit_bp.route("/fruits/<int:fruit_id>", methods=["PATCH"])
@auth_token
@auth_admin
def edit_fruit(decoded, fruit_id):
    data = request.get_json()
    if "price" in data:
        if type(data["price"]) is not int or data["price"] <= 0:
            return jsonify(error="Invalid price"), 400
    try:
        fruit = fruit_repository.edit_fruit(id=fruit_id, **data)
        
        if fruit is None:
            return jsonify(error="Fruit not found"), 404
        
        return jsonify(fruit), 200
    except SQLAlchemyError:
        return jsonify(error="Internal Server Error"), 500