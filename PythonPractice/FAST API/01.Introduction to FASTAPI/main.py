

from fastapi import  FastAPI,HTTPException
from fastapi.responses import RedirectResponse
from pydantic import BaseModel

app=FastAPI(
    title="FASTAPI Introduction",
    description="A Simple FastAPI application to domanstrating basic concepts",
    version="1.0.0"
)

#In-Momory store for items
items={}

#Pydantic model for item creation
class Item(BaseModel):
    name:str
    description:str
    price:float
    tax: float=None

#Basic root endpoint
@app.get("/", include_in_schema=False)
def read_root():
    return RedirectResponse(url="/docs")
# @app.get("/")
# def read_root():
#     return {"message":"Welcome to FastAPI","docs":"/docs","redoc":"/redoc"}

#Get all items
@app.get("/items/")
def read_items():
    return {"items":items}

#Create a new item
# @app.post("/items/")
# def create_item(item:Item):
#     item_id=len(items)+1
#     items[item_id]=item.dict()
#     return {"item_id":item_id, "item": items[item_id]}

#Get item by ID

@app.get("/items/{item_id}")
def read_item(item_id:int):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    
    return {"item_id": item_id,"item": items[item_id]}
#Create an Item
@app.post("/items/")
def create_item(item: Item):
    item_id = len(items) + 1
    items[item_id] = item.model_dump()
    return {"item_id": item_id, "item": items[item_id]}

# Update an existing item using PUT method

@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):

    # Check whether the item exists
    if item_id not in items:
        raise HTTPException(
            status_code=404,
            detail="Item not found"
        )

    # Update the existing item
    items[item_id] = item.model_dump()

    return {
        "message": "Item updated successfully",
        "item_id": item_id,
        "item": items[item_id]
    }


#Deleting an item

@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")

    del items[item_id]
    return {"message": "Item deleted successfully", "item_id": item_id}

                                         

# from fastapi import  FastAPI
# from fastapi.responses import RedirectResponse
# from pydantic import BaseModel
# from itertools import count
# app = FastAPI(
#     title="My First API",
#     description="A simple API that Says Hello")

# class Student(BaseModel):
 
#   name:str
#   age:int
#   grade:int


# #Instead of Hello Message I want to display the docs





# # #Basic root endpoint
# # @app.get("/")
# # def say_hello():
# #     return {"message": "Hello, world"}

# @app.get("/",include_in_schema=False)
# def read_root():
#     return RedirectResponse(url="/docs")

# #Post Student
# students = []
# student_ids = count(1)

# @app.post("/students/")
# def create_student(student: Student):
#     new_student = {
#         "stu_id": next(student_ids),
#         "name": student.name,
#         "age": student.age,
#         "grade": student.grade,
#     }

#     students.append(new_student)
#     return new_student
# #Get Student

# @app.get("/students/")
# def get_students():
#     return students

# #put method
# @app.put("/students/{stu_id}")
# def update_student(stu_id: int, student: Student):

#     for stu in students:
#         if stu["stu_id"] == stu_id:

#             stu["name"] = student.name
#             stu["age"] = student.age
#             stu["grade"] = student.grade

#             return {
#                 "message": "Student updated successfully",
#                 "student": stu
#             }

#     return {"message": "Student not found"}