from typing import Optional

from pydantic import BaseModel



class StudentCreate(BaseModel):
    roll : str
    name: str
    age : int
    mobile : str


class StudentResponse(StudentCreate):
    id:int


    class Config:
        from_attributes = True


class StudentUpdate(BaseModel):
    name : Optional[str]=None
    roll : Optional[str]=None
    age : Optional[int]=None
    mobile : Optional[str]=None