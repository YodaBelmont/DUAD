from sqlalchemy import select, update, delete
from sqlalchemy.orm import Session
from models import Invoice
from datetime import date

class InvoiceRepository:
    def __init__(self, engine):
        self.engine = engine

    def get_invoices(self, user_id):
        with Session(self.engine) as session:
            query = select(Invoice).where(Invoice.user_id == user_id)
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


    # def new_invoice(self, user_id, total):
    #     with Session(self.engine) as session:
    #         new_invoice = Invoice(user_id= user_id, date= date.today(), total=total)
    #         session.add(new_invoice)
    #         session.commit()
    #         return {
    #                 "id": new_invoice.id,
    #                 "user_id": new_invoice.user_id,
    #                 "entry_date": new_invoice.date,
    #                 "total": new_invoice.total
    #                 }


    def edit_invoice(self, **kwargs):
        with Session(self.engine) as session:
            invoice_id = kwargs.get("invoice_id")
            if not invoice_id:
                raise Exception("You must provide invoice id value")
            
            invoice = select(Invoice).where(Invoice.id == invoice_id)
            
            if not invoice:
                raise Exception("Invoice not found")
            
            query = update(Invoice).where(Invoice.id == kwargs["id"])
            
            if "user_id" in kwargs:
                query = query.values(user_id=kwargs["user_id"])
            if "total" in kwargs:
                    query = query.values(total=kwargs["total"])
            
            session.execute(query)
            session.commit()


    def delete_invoice(self, invoice_id):
        with Session(self.engine) as session:
            invoice = session.get(Invoice, invoice_id)
            
            if not invoice:
                raise Exception("Invoice not found")
            
            query = delete(Invoice).where(Invoice.id == invoice_id)
            session.commit(query)
            session.commit()
        return invoice