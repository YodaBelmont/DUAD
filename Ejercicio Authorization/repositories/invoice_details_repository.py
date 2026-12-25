from sqlalchemy import select, update, delete
from sqlalchemy.orm import Session
from models import Fruit, InvoiceDetails, Invoice
from datetime import date

class InvoiceDetailsRepository:
    def __init__(self, engine):
        self.engine = engine


    def generate_detail(self, requested_amount, requested_item, user_id, total):
        with Session(self.engine) as session:
            fruit = session.get(Fruit, requested_item)
            unit_price = fruit.price
            query = update(Fruit).where(Fruit.id == fruit.id).values(stock= Fruit.stock - requested_amount)
            session.execute(query)
            new_invoice = Invoice(user_id= user_id, date= date.today(), total=total)
            session.add(new_invoice)
            session.flush()
            invoice_details = InvoiceDetails(invoice_id=new_invoice.id, fruit_id=requested_item, unit_price=unit_price, quantity=requested_amount)
            session.add(invoice_details)
            session.commit()
            return {"invoice": {
                    "id": new_invoice.id,
                    "user_id": new_invoice.user_id,
                    "entry_date": new_invoice.date,
                    "total": new_invoice.total
                    },"invoice details":{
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


    # def change_stock(self, fruit_id, requested_amount):
    #     with Session(self.engine) as session:
    #         query = update(Fruit).where(Fruit.id == fruit_id).values(stock= Fruit.stock - requested_amount)
            
    #         session.execute(query)
    #         session.commit()