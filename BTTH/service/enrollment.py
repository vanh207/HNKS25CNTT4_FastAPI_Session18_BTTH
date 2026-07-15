from sqlalchemy.orm import Session 
from sqlalchemy.exc import IntegrityError
from models import EnrollmenttModel,CourseModel,  StudentModel, CourseStatus, StudentStatus
from schemas import EnrollmentCreate
from collections.abc import Callable
from fastapi import HTTPException, status
from fastapi.requests import Request
from responds import SuccessfulRespond

find_the_student:Callable[[Session, int], StudentModel | None] = lambda the_data, id_student: the_data.query(StudentModel).filter(StudentModel.id == id_student).first()
find_the_course :Callable[[Session, int], StudentModel | None] = lambda the_data, id_course: the_data.query(CourseModel).filter(CourseModel.id == id_course).first()
# count_the_student_in_this :Callable[[Session, int], int]= lambda the_data , the_course_id: the_data.query(EnrollmenttModel).filter(EnrollmenttModel.course_id == the_course_id).count()

def add_enrollment(request: Request, db: Session, new_enroll: EnrollmentCreate):
    student= find_the_student(db, new_enroll.student_id)
    course = find_the_course(db, new_enroll.course_id)
    if (student is None) or (course is None):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Lỗi ! không có mã sinh viên và mã khóa học"
        )
        
    if student.status != StudentStatus.ACTIVE:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Lỗi ! sinh viên này đã không còn Active"
        )
    # print(course.status)
    # print(CourseStatus.OPEN)
    if course.status != CourseStatus.OPEN:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Lỗi ! Khóa học này đã đóng"
        )
    new_data = EnrollmenttModel(**new_enroll.model_dump())
    try:
        db.add(new_data)
        db.commit()
    except IntegrityError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Lỗi sinh viên này đã đăng ký !"
        )
    else:
        db.refresh(new_data)
        
    return SuccessfulRespond(
        status_code=status.HTTP_201_CREATED,
        message="Thêm khóa học thành công",
        data=new_data,
        request=request.url.path
    )