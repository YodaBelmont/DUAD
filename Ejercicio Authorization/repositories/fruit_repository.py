from sqlalchemy import select, update, delete
from sqlalchemy.orm import Session
from models import Fruit

class FruitRepository:
    def __init__(self, engine):
        self.engine = engine


    def insert_fruit(self, name, price, entry_date, stock):
        with Session(self.engine) as session:
            fruit = Fruit(name=name, price=price, entry_date=entry_date, stock=stock)
            session.add(fruit)
            session.commit()
            return {
                "fruit":{
                    "id": fruit.id,
                    "name": fruit.name,
                    "entry_date": fruit.entry_date,
                    "price": fruit.price,
                    "stock": fruit.stock
                    }}


    def get_fruits(self):
        with Session(self.engine) as session:
            query = select(Fruit)
            fruits = session.scalars(query).all()
            return [{
                    "id": fruit.id,
                    "name": fruit.name,
                    "entry_date": fruit.entry_date,
                    "price": fruit.price,
                    "stock": fruit.stock
                }
                for fruit in fruits]


    def edit_fruit(self, **kwargs):
        with Session(self.engine) as session:
            
            if "id" not in kwargs:
                raise Exception("You must provide fruit id value")
            
            fruit = session.get(Fruit, kwargs["id"])
            
            if not fruit:
                raise Exception("Fruit not found")
            
            query = update(Fruit).where(Fruit.id == kwargs["id"])
            
            if "name" in kwargs:
                query = query.values(name=kwargs["name"])
            if "price" in kwargs:
                query = query.values(price=kwargs["price"])
            if "entry_date" in kwargs:
                query = query.values(entry_date=kwargs["entry_date"])
            if "stock" in kwargs:
                query = query.values(stock=kwargs["stock"])
            
            session.execute(query)
            session.commit()
            return {
                "fruit":{
                    "id": fruit.id,
                    "name": fruit.name,
                    "entry_date": fruit.entry_date,
                    "price": fruit.price,
                    "stock": fruit.stock
                    }}


    def delete_fruit(self, fruit_id):
        with Session(self.engine) as session:
            
            fruit = session.get(Fruit, fruit_id)
            
            if fruit is None:
                raise Exception("Fruit not found")
            
            session.delete(fruit)
            session.commit()
            return {
                "fruit":{
                    "id": fruit.id,
                    "name": fruit.name,
                    "entry_date": fruit.entry_date,
                    "price": fruit.price,
                    "stock": fruit.stock
                    }}

    def get_by_id(self, fruit_id):
        with Session(self.engine) as session:
            fruit = session.get(Fruit, fruit_id)
            return {
                "fruit":{
                    "id": fruit.id,
                    "name": fruit.name,
                    "entry_date": fruit.entry_date,
                    "price": fruit.price,
                    "stock": fruit.stock
                    }}


