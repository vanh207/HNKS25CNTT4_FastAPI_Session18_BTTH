from database import Base
from sqlalchemy import Integer, ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship


class EnrollmenttModel(Base):
    __tablename__ = "enrollments"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    student_id: Mapped[int] = mapped_column(Integer, ForeignKey("students.id"), nullable=False)
    course_id: Mapped[int] = mapped_column(Integer, ForeignKey("courses.id"), nullable=False)
    
    courses = relationship("CourseModel", back_populates="enrollment")
    students = relationship("StudentModel", back_populates="enrollment")
    
    __table_args__  = (
        UniqueConstraint("student_id", "course_id", name="_student_course_uc"),
    )