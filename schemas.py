from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field
from typing import List, Optional

class ComplaintBase(BaseModel):
    Date: datetime
    LabelStatus: Optional[bool] = Field(default=False)
    Topic: str
    Subtopic: str
    complaint_text: str

    model_config = ConfigDict(arbitrary_types_allowed=True)

class ComplaintCreate(ComplaintBase):
    pass

class Complaint(ComplaintBase):
    ComplaintId: int
    CustomerId: int

    class Config:
        orm_mode = True

class CustomerBase(BaseModel):
    CustomerType: Optional[str]
    CustomerName: str
    PhoneNumber: str
    Addresses: str

    model_config = ConfigDict(arbitrary_types_allowed=True)

class CustomerCreate(CustomerBase):
    pass

class Customer(CustomerBase):
    CustomerId: int
    Complaints: List[Complaint] = []

    class Config:
        from_attributes = True

class CustomerComplaintCreate(BaseModel):
    CustomerType: Optional[str]
    CustomerName: str
    PhoneNumber: str
    Addresses: str
    complaint_text: str

    class Config:
        arbitrary_types_allowed = True
