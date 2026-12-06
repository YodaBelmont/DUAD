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
            session.refresh(fruit)
        return fruit


    def get_all_fruits(self):
        with Session(self.engine) as session:
            query = select(Fruit)
            
            fruits = session.scalars(query).all()
            for fruit in fruits:
                print(fruit.id, fruit.name, fruit.price, fruit.entry_date, fruit.stock)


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


    def delete_fruit(self, fruit_id):
        with Session(self.engine) as session:
            
            fruit = session.get(Fruit, fruit_id)
            
            if not fruit:
                raise Exception("Fruit not found")
            
            query = delete(Fruit).where(Fruit.id == fruit_id)
            session.execute(query)
            session.commit()

    def get_by_id(self, fruit_id):
        with Session(self.engine) as session:
            query = select(Fruit).where(Fruit.id==fruit_id)
            fruit = session.scalars(query).first()
            return fruit


