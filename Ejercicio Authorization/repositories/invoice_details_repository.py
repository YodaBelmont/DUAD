from sqlalchemy import select, update, delete
from sqlalchemy.orm import Session
from models import Fruit, InvoiceDetails


class InvoiceDetailsRepository:
    def __init__(self, engine):
        self.engine = engine


    def generate_detail(self, invoice_id, requested_amount, requested_item):
        with Session(self.engine) as session:
            self.change_stock(requested_item, requested_amount)
            fruit = session.get(Fruit, requested_item)
            unit_price = fruit.price
            invoice_details = InvoiceDetails(invoice_id=invoice_id, fruit_id=requested_item, unit_price=unit_price, quantity=requested_amount)
            session.add(invoice_details)
            session.commit()
            return {"invoice details":{
                "id": invoice_details.id,
                "invoice id": invoice_details.invoice_id,
                "Item id": invoice_details.fruit_id,
                "unit price": invoice_details.unit_price,
                "quantity": invoice_details.quantity
            }}


    def get_total(self, item_id, requested_amount):
        with Session(self.engine) as session:
            item = session.get(Fruit, item_id)
            
            if item is None:
                return None
            
            if item.stock < requested_amount:
                return None
            
            total_items_price = item.price * requested_amount
            return total_items_price


    def change_stock(self, fruit_id, requested_amount):
        with Session(self.engine) as session:
            query = update(Fruit).where(Fruit.id == fruit_id).values(stock= Fruit.stock - requested_amount)
            
            session.execute(query)
            session.commit()