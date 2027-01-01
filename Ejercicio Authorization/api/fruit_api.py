from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from flask import Blueprint, request, jsonify
import json
from repositories.fruit_repository import FruitRepository
from jwt_manager import JWTManager
from db import DbManager
from utils.decorator import auth_admin, auth_token
from cache.cache_manager import CacheManager

db_manager = DbManager()

db_manager.create_tables()
engine = db_manager.engine

fruit_bp = Blueprint("fruits", __name__)
fruit_repository = FruitRepository(engine)

jwt_manager = JWTManager()

cache_manager =  CacheManager("PLACEHOLDER", 00000, "PLACEHOLDER")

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
    cache_manager.store_data(f"fruit:{new_fruit["id"]}", json.dumps(new_fruit))
    cache_manager.delete_data("fruits:initialized")
    
    return jsonify(new_register= new_fruit), 201


@fruit_bp.route("/fruits/<int:fruit_id>", methods=["DELETE"])
@auth_token
@auth_admin
def delete_fruit(decoded, fruit_id):
    try:
        fruit = fruit_repository.get_by_id(fruit_id)
        
        if fruit is None:
            return jsonify(error="Fruit not found"), 404
        
        deleted_fruit = fruit_repository.delete_fruit(fruit_id)
        cache_manager.delete_data(f"fruit:{deleted_fruit["id"]}")
        
        return jsonify(message="Fruit deleted"), 200
    except IntegrityError:
        return jsonify(error= "Cannot delete fruit due to related records"), 409
    except Exception:
        return jsonify(error="Internal server error"), 500


@fruit_bp.route("/fruits")
@auth_token
@auth_admin
def get_fruits(decoded):
    if cache_manager.check_key("fruits:initialized"):
        data = cache_manager.get_with_pattern("fruit:*")
        print("showing fruits in redis")
        return jsonify(data), 200
    else:
        fruits = fruit_repository.get_fruits()
        print(fruits)
        cache_manager.store_all_data(fruits)
        cache_manager.store_data("fruits:initialized", 1)
        print("showing fruits in db")
        return jsonify(fruits), 200


@fruit_bp.route("/fruits/<int:fruit_id>")
@auth_token
@auth_admin
def get_by_id(decoded, fruit_id):
    try:
        fruit_from_cache = cache_manager.get_data(f"fruit:{fruit_id}")
        
        if fruit_from_cache is not None:
            fruit_from_cache = json.loads(fruit_from_cache)
            return jsonify(fruit= fruit_from_cache), 200
        
        fruit = fruit_repository.get_by_id(fruit_id)
        if fruit is None:
            return jsonify(error="Fruit not found"), 404
        
        cache_manager.store_data(f"fruit:{fruit_id}", json.dumps(fruit))
        
        return jsonify(fruit=fruit), 200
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
        
        cache_manager.store_data(f"fruit:{fruit["id"]}", json.dumps(fruit))
        return jsonify(fruit), 200
    except SQLAlchemyError:
        return jsonify(error="Internal Server Error"), 500