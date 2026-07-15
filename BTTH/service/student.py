from sqlalchemy.orm import Session 
# from sqlalchemy.exc import IntegrityError-
from models import  StudentModel
from schemas import  OutputForGetDetailStudent
from collections.abc import Callable
from fastapi import HTTPException, status
from fastapi.requests import Request
from responds import SuccessfulRespond

find_the_student:Callable[[Session, int], StudentModel | None] = lambda the_data, id_student: the_data.query(StudentModel).filter(StudentModel.id == id_student).first()
# count_the_student_in_this :Callable[[Session, int], int]= lambda the_data , the_course_id: the_data.query(EnrollmenttModel).filter(EnrollmenttModel.course_id == the_course_id).count()

def get_detail(request: Request, db: Session, id: int):
    student= find_the_student(db, id)
    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy mã sinh viên"
        )
    course = [enroll.courses for enroll in student.enrollment]
    the_detail = OutputForGetDetailStudent(
        student=student,
        department=student.department_stu,
        course=course
    )
    return SuccessfulRespond(
        status_code=status.HTTP_200_OK,
        message="Học sinh chi tiết",
        data=the_detail,
        request=request.url.path
    )