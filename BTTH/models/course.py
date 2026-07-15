from database import Base
from sqlalchemy import Integer, String, Enum
from sqlalchemy.orm import Mapped, mapped_column, relationship
import enum

class CourseStatus(str, enum.Enum):
    OPEN = "OPEN"
    CLOSED = "CLOSED"


class CourseModel(Base):
    __tablename__ = "courses"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(50), nullable=False)
    status: Mapped[str] = mapped_column(Enum(CourseStatus), default=CourseStatus.OPEN, nullable=False)
    
    enrollment = relationship("EnrollmenttModel", back_populates="courses")
   
    
