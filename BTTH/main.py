from database import create_data
from models import student, enrollment, course, department
from fastapi import FastAPI
from exception import handler_exception
from routers.enrollment import router as router_enrollment
from routers.student import router as router_student


app = FastAPI()
create_data()
handler_exception(app)

app.include_router(router_enrollment)
app.include_router(router_student)


@app.get("/")
def home() -> dict[str, str | None]:
    return {
        "message": "Đang thử API",
        "data": None
    }
