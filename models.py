from datetime import datetime, timezone
from sqlalchemy import Column, DateTime, Integer, String, ForeignKey, Boolean, func
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base
from database import Base

class Customer(Base):
    __tablename__ = "customers"
    CustomerId = Column(Integer, primary_key=True, index=True)
    CustomerType = Column(String(255), index=True, nullable=True)
    CustomerName = Column(String(255), index=True)
    PhoneNumber = Column(String(11), index=True)
    Addresses = Column(String(255), index=True)
    complaints = relationship("Complaint", back_populates="customer")

class Complaint(Base):
    __tablename__ = "complaints"
    ComplaintId = Column(Integer, primary_key=True, index=True)
    Date = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    LabelStatus = Column(Boolean, default=False)
    Topic = Column(String(255), index=True)
    Subtopic = Column(String(255), index=True)
    complaint_text = Column(String(2000))
    CustomerId = Column(Integer, ForeignKey('customers.CustomerId'))
    customer = relationship("Customer", back_populates="complaints")
