from flask import Blueprint, request, jsonify
from models import Fruit
from repositories.fruit_repository import FruitRepository
from jwt_manager import JWTManager
from db import DbManager
from utils.decorator import auth_user

db_manager = DbManager()

db_manager.create_tables()
engine = db_manager.engine

fruit_bp = Blueprint("fruits", __name__)
fruit_repository = FruitRepository(engine)

jwt_manager = JWTManager()


@fruit_bp.route("/fruits",methods=["POST"])
@auth_user
def insert_fruit(decoded):
    data = request.get_json()
    
    name = data.get("name")
    price = data.get("price")
    entry_date = data.get("entry_date")
    stock = data.get("stock")
    
    if name is None or price is None or entry_date is None or stock is None:
        return jsonify(error="Missing required fields"), 400
    
    new_fruit = fruit_repository.insert_fruit(name, price, entry_date, stock)
    
    return jsonify(new_register= {
        "id":new_fruit.id,
        "name":new_fruit.name,
        "price":new_fruit.price,
        "entry_date":new_fruit.entry_date,
        "stock":new_fruit.stock,}), 201


@fruit_bp.route("/fruit", methods=["DELETE"])
@auth_user
def delete_fruit(decoded):
    data =  request.get_json()
    
    fruit_id = data.get("id")
    
    if not fruit_id:
        return jsonify(error="Missing required fields"), 400
    fruit = fruit_repository.get_by_id(fruit_id)
    fruit_repository.delete_fruit(fruit_id)
    
    return jsonify(deleted_fruit= {
        "id":fruit.id,
        "name":fruit.name,
        "price":fruit.price,
        "entry_date":fruit.entry_date,
        "stock":fruit.stock,}), 201

