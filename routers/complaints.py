from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
import models
import schemas
import database
from azure_openai import classify_complaint
from datetime import datetime, timezone

router = APIRouter(
    prefix="/complaints",
    tags=["complaints"],
    responses={404: {"description": "Not Found"}},
)

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/full", response_model=schemas.Complaint)
def create_customer_and_complaint(customer_complaint: schemas.CustomerComplaintCreate, db: Session = Depends(get_db)):
    try:
        # Telefon numarasına göre müşteri kontrolü
        db_customer = db.query(models.Customer).filter(models.Customer.PhoneNumber == customer_complaint.PhoneNumber).first()
        if not db_customer:
            # Müşteri mevcut değilse yeni müşteri oluştur
            db_customer = models.Customer(
                CustomerType=customer_complaint.CustomerType,
                CustomerName=customer_complaint.CustomerName,
                PhoneNumber=customer_complaint.PhoneNumber,
                Addresses=customer_complaint.Addresses
            )
            db.add(db_customer)
            db.commit()
            db.refresh(db_customer)

        # Şikayeti oluştur ve mevcut müşteriye ekle
        topic, subtopic, label_status = classify_complaint(customer_complaint.complaint_text)
        db_complaint = models.Complaint(
            Date=datetime.now(timezone.utc),
            LabelStatus=label_status,
            Topic=topic,
            Subtopic=subtopic,
            complaint_text=customer_complaint.complaint_text,
            CustomerId=db_customer.CustomerId
        )
        db.add(db_complaint)
        db.commit()
        db.refresh(db_complaint)
        return db_complaint

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    


# complaints.py

@router.get("/filter", response_model=List[schemas.Complaint])
def read_complaints_by_topic(topic: Optional[str] = None, subtopic: Optional[str] = None, db: Session = Depends(get_db)):
    query = db.query(models.Complaint)
    if topic:
        query = query.filter(models.Complaint.Topic == topic)
    if subtopic:
        query = query.filter(models.Complaint.Subtopic == subtopic)
    complaints = query.all()
    return complaints


@router.get("/{complaint_id}", response_model=schemas.Complaint)
def read_complaint(complaint_id: int, db: Session = Depends(get_db)):
    db_complaint = db.query(models.Complaint).filter(models.Complaint.ComplaintId == complaint_id).first()
    if db_complaint is None:
        raise HTTPException(status_code=404, detail="Complaint not found")
    return db_complaint

@router.get("/", response_model=List[schemas.Complaint])
def read_complaints(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    complaints = db.query(models.Complaint).offset(skip).limit(limit).all()
    return complaints

@router.delete("/{complaint_id}")
def delete_complaint(complaint_id: int, db: Session = Depends(get_db)):
    db_complaint = db.query(models.Complaint).filter(models.Complaint.ComplaintId == complaint_id).first()
    if db_complaint is None:
        raise HTTPException(status_code=404, detail="Complaint not found")
    db.delete(db_complaint)
    db.commit()
    return {"detail": "Complaint deleted"}
