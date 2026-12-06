from sqlalchemy import select, update, delete
from sqlalchemy.orm import Session
from models import Fruit


class InvoiceDetailsRepository:
    def __init__(self, engine):
        self.engine = engine


    def get_total(self, item_id, requested_amount):
        with Session(self.engine) as session:
            item = session.get(Fruit, item_id)
            
            if item.stock < requested_amount:
                return None
            
            total_items_price = item.price * requested_amount
            self.change_stock(item_id, requested_amount)
            return total_items_price


    def change_stock(self, fruit_id, requested_amount):
        with Session(self.engine) as session:
            query = update(Fruit).where(Fruit.id == fruit_id).values(stock= Fruit.stock - requested_amount)
            
            session.execute(query)
            session.commit()