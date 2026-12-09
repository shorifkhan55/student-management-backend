from pydantic_core.core_schema import none_schema

from repository.student_repository import StudentRepository
from schema import  StudentCreate, StudentUpdate,StudentResponse
from model.students import Student


def update_student(student_update: StudentUpdate):
    model=StudentUpdate(**student_update.model_dump())
    return StudentResponse.model_validate(model)


class StudentService:
    def __init__(self):
        self.student_repository = StudentRepository()


    def get_students(self):
        students=self.student_repository.get_students()
        response_list=[]
        for student in students:
            response_list.append(StudentResponse.model_validate(student))
        return response_list

    def get_student_by_id(self,roll):
        students = self.student_repository.get_students()
        for student in students:
            if student.roll == roll:
                return StudentResponse.model_validate(student)



    def add_student(self,student_create: StudentCreate):
        model=Student(**student_create.model_dump())
        db_object = self.student_repository.add_student(model)
        return  StudentResponse.model_validate(db_object)



    def update_student(self,roll: str, student_update: StudentUpdate):
        dict_data = student_update.model_dump(exclude_none= True, exclude_unset= True)
        db_object = self.student_repository.update_student_by_id(roll, dict_data)
        return StudentResponse.model_validate(db_object)

    def delete_student(self,roll: str):
        return self.student_repository.delete_student_by_id(roll)


