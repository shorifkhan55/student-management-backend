
from model.students import Student
from model.courses import Courses
from fastapi import FastAPI, APIRouter
from database import engine, Base
from routers.student_controller import router
Base.metadata.create_all(bind=engine)

app=FastAPI(title="Student Management System")

app.include_router(router)


