from fastapi import APIRouter, status
from fastapi.requests import Request
# from sqlalchemy.orm import Session
from schemas import EnrollmentCreate, EnrollmentOutput
# from models import EnrollmenttModel
from responds import StandarRespond
from service import add_enrollment
from database import database
router = APIRouter(
    prefix="/enrollments",
    tags=["Enrollment"]
)

@router.post("/", response_model=StandarRespond[EnrollmentOutput], status_code=status.HTTP_201_CREATED)
def create_new_enrollment(request: Request,db: database, new_enroll: EnrollmentCreate):
    return add_enrollment(request=request, db=db, new_enroll=new_enroll)