from database import sessionLocal
from model.students import Student



class StudentRepository:
    def __init__(self):
        self.connection = sessionLocal()


    def get_students(self):
            student = self.connection.query(Student).all()
            return student

    def add_student(self, student: Student):
        self.connection.add(student)
        self.connection.flush()
        self.connection.refresh(student)
        self.connection.commit()
        return student

    def get_student_by_id(self,student_id):
        student = self.connection.query(Student).filter(Student.id == student_id).first()
        return student

    def update_student_by_id(self,student_roll,student_update: dict):
        student = self.connection.query(Student).filter(Student.roll == student_roll).first()
        if not student:
            return None

        for key, value in student_update.items():
            if hasattr(student, key):
                setattr(student, key, value)

        self.connection.commit()
        self.connection.refresh(student)
        return student

    def delete_student_by_id(self,roll):
        student = self.connection.query(Student).filter(Student.roll == roll).first()
        self.connection.delete(student)
        self.connection.commit()
