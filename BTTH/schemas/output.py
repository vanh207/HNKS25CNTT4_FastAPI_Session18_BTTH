from pydantic import BaseModel, ConfigDict

class CourseOutput(BaseModel):
    name: str
    status: str 
    model_config = ConfigDict(
        from_attributes= True
    )

class StudentOutput(BaseModel):
    full_name: str
    status: str 
    model_config = ConfigDict(
        from_attributes= True
    )

    
class DepartmentOutput(BaseModel):
    id: int
    name: str
    model_config = ConfigDict(
        from_attributes= True
    )

class EnrollmentOutput(BaseModel):
    id: int 
    student_id: int
    course_id: int 
    model_config = ConfigDict(
        from_attributes= True
    )

class OutputForGetDetailStudent(BaseModel):
    student: StudentOutput
    department: DepartmentOutput
    course: list[CourseOutput]