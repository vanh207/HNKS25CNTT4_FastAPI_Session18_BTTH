from fastapi import APIRouter, status
from fastapi.requests import Request
# from sqlalchemy.orm import Session
from schemas import  OutputForGetDetailStudent
# from models import EnrollmenttModel
from responds import StandarRespond
from service import get_detail
from database import database
router = APIRouter(
    prefix="/students",
    tags=["Student"]
)

@router.get("/{student_id}", response_model=StandarRespond[OutputForGetDetailStudent], status_code=status.HTTP_200_OK)
def get_detail_student(request: Request,student_id: int, db: database):
    return get_detail(request, db, student_id)