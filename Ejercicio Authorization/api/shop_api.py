from flask import Blueprint, request, jsonify
from repositories.fruit_repository import FruitRepository
from repositories.invoice_details_repository import InvoiceDetailsRepository
from repositories.invoice_repository import InvoiceRepository
from jwt_manager import JWTManager
from db import DbManager
from utils.decorator import auth_user


db_manager = DbManager()

db_manager.create_tables()
engine = db_manager.engine

shop_bp = Blueprint("shop", __name__)
fruit_repository = FruitRepository(engine)
invoice_details_repo = InvoiceDetailsRepository(engine)
invoice_repository = InvoiceRepository(engine)

jwt_manager = JWTManager()

@shop_bp.route("/buy", methods=["POST"])
@auth_user
def buy_product(decoded):
    data = request.get_json()
    requested_item = data.get("item_id")
    requested_amount = data.get("amount")

    if not requested_amount or not requested_item:
        return jsonify(error="Missing required fields"), 400

    total = invoice_details_repo.get_total(requested_item, requested_amount)

    if total is None:
        return jsonify(error="No stock available"), 404

    invoice = invoice_repository.new_invoice(decoded["id"],total)
    invoice_details = invoice_details_repo.generate_detail(invoice.get("id"), requested_amount, requested_item)

    return jsonify(invoice, invoice_details), 201







