from typing import Optional

from fastapi import FastAPI,Path
from pydantic import BaseModel
app = FastAPI()
class Student(BaseModel):
    name: str
    age: int
    year: str
class UpdateStudent(BaseModel):
    name: Optional[str]=None
    age: Optional[int]=None
    year: Optional[str]=None
Students={
    1:{
        "name":"John",
        "age":17,
        "year":"Year 12"
        }
}

@app.get("/get-student/{student_id}")
def get_student(student_id:int=Path(...,Description="The ID of the student you want to view")):
    return Students[student_id]

@app.get("/get-by-name/{student_id}")
def get_student(*,student_id:int,name:Optional[str]=None,test:int):
    for student_id in Students:
        if Students[student_id]["name"]==name:
            return Students[student_id]
    return {"Data":"Not Found"}

@app.post("/create-student/{student_id}")
def create_student(student_id:int,student:Student):
    if student_id in Students:
        return {"Error":"Student already exists"}
    Students[student_id]=student
    return Students[student_id] 
@app.put("/update-student/{student_id}")
def update_student(student_id:int,student:UpdateStudent):
    if student_id not in Students:
        return {"Error":"Student does not exist"}
    if student.name!=None:
        Students[student_id].name=student.name 
    if student.age!=None:
        Students[student_id].age=student.age    
    if student.year!=None:
        Students[student_id].year=student.year

    return Students[student_id] 
@app.delete("/delete-student/{student_id}")
def delete_student(student_id:int):
    if student_id not in Students:
        return {"Error":"Student does not exist"}
    del Students[student_id]
    return {"Message":"Student deleted successfully"}


