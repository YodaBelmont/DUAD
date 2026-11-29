from sqlalchemy import select, update, delete
from sqlalchemy.orm import Session
from models import User, Invoices
import hashlib

class UserRepository:
    def __init__(self, engine):
        self.engine = engine


    def create_user(self, name, email, password, role):
        with Session(self.engine) as session:
            new_user = User(name=name, email=email, password=password, role=role)
            session.add(new_user)
            session.commit()
            session.refresh(new_user)
        return new_user


    # def get_all_users(self):
    #     with Session(self.engine) as session:
    #         query = select(User)
            
    #         users = session.scalars(query).all()
    #         for user in users:
    #             print(user.id, user.name, user.email, user.role)


    def edit_user(self, **kwargs):
        with Session(self.engine) as session:
            
            if "id" not in kwargs:
                raise Exception("You must provide user id value")
            
            user = session.get(User, kwargs["id"])
            
            if not user:
                raise Exception("User not found")
            
            query = update(User).where(User.id == kwargs["id"])
            
            if "name" in kwargs:
                query = query.values(user_id=kwargs["name"])
            if "email" in kwargs:
                query = query.values(brand=kwargs["email"])
            if "role" in kwargs:
                query = query.values(model=kwargs["role"])
            
            session.execute(query)
            session.commit()


    def delete_user(self, user_id):
        with Session(self.engine) as session:
            
            user = session.get(User, user_id)
            
            if not user:
                raise Exception("User not found")
            
            query = delete(User).where(User.id == user_id)
            session.execute(query)
            session.commit()


    def get_by_credentials(self, name, password):
        with Session(self.engine) as session:
            query = select(User).where(User.name == name, User.password == password)
            user = session.scalars(query).first()
            return user

    def get_by_id(self, user_id):
        with Session(self.engine) as session:
            query = select(User).where(User.id==user_id)
            user = session.scalars(query).first()
            return user

    def generate_password(self, password):
        hashed_password = hashlib.md5(password.encode()).hexdigest()
        return hashed_password
