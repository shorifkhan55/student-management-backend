from service.student_service import StudentService
from fastapi import APIRouter, status, HTTPException
from schema import StudentCreate,StudentUpdate,StudentResponse

router = APIRouter(prefix="/students",tags=["Student"])


@router.get("/students", status_code=status.HTTP_200_OK)
def get_students():
    service = StudentService()
    return service.get_students()

@router.post("/student", status_code=status.HTTP_201_CREATED)
def add_student(student: StudentCreate):
    service = StudentService()
    return service.add_student(student)

@router.get("/student/{student_roll}", status_code=status.HTTP_200_OK)
def get_student(student_roll):
    service = StudentService()
    return service.get_student_by_id(student_roll)

@router.patch("/studentupdate", status_code=status.HTTP_200_OK)
def update_student(roll:str,student: StudentUpdate):
    service = StudentService()
    return service.update_student(roll,student)

@router.delete("/student/{student_roll}", status_code=status.HTTP_200_OK)
def delete_student(student_roll: str):
    service = StudentService()
    deleted = service.delete_student(student_roll)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found",
        )
    return {"message": "Student deleted", "roll": student_roll}
