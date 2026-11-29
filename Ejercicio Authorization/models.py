from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import String, ForeignKey
from datetime import date
from sqlalchemy import Date

class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"
    
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    
    name: Mapped[str] = mapped_column(String(50))
    email: Mapped[str] = mapped_column(String(100), unique=True)
    password: Mapped[str] = mapped_column(String(32))
    role: Mapped[str] = mapped_column(String(10), default="user")
    
    invoices: Mapped[list["Invoices"]] = relationship(back_populates="user")


class Invoices(Base):
    __tablename__ = "invoices"
    
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    
    date: Mapped[date] = mapped_column(Date)
    total: Mapped[int] = mapped_column()
    
    user: Mapped["User"] = relationship(back_populates="invoices")
    invoice_details: Mapped[list["Invoice_details"]] = relationship(back_populates="invoice")


class Fruit(Base):
    __tablename__ = "fruits"
    
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    
    name: Mapped[str] = mapped_column(String(50))
    price: Mapped[int] = mapped_column()
    entry_date: Mapped[date] = mapped_column(Date)
    stock: Mapped[int] = mapped_column(default=0)
    
    invoice_details: Mapped[list["Invoice_details"]] = relationship(back_populates="fruit")


class Invoice_details(Base):
    __tablename__ = "invoice_details"
    
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    invoice_id: Mapped[int] = mapped_column(ForeignKey("invoices.id"))
    fruit_id: Mapped[int] = mapped_column(ForeignKey("fruits.id"))
    
    unit_price: Mapped[int] = mapped_column()
    quantity: Mapped[int] = mapped_column()
    
    fruit: Mapped["Fruit"] = relationship(back_populates="invoice_details")
    invoice: Mapped["Invoices"] = relationship(back_populates="invoice_details")
