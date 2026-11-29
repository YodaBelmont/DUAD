from sqlalchemy import select, update, delete
from sqlalchemy.orm import Session
from models import Invoices
import hashlib

class InvoiceRepository:
    def __init__(self, engine):
        self.engine = engine

    def get_invoices(self, user_id):
        with Session(self.engine) as session:
            query = select(Invoices).where(Invoices.user_id == user_id)
            invoices = session.scalars(query).all()
            return {
                "invoices":[{
                    "id": invoice.id,
                    "user_id": invoice.user_id,
                    "date": invoice.date,
                    "total": invoice.total
                }
                for invoice in invoices]
            }