from fastapi import FastAPI
from pydantic import BaseModel

new = FastAPI()

class User(BaseModel):
    name:str
    age:int

#Home route
@new.get("/")
def home():
    return{"message":"Happy new year"}

#About route
@new.get("/about")
def about():
    return{"message":"This is my about page"}

# Users route
@new.get("/users")
def user():
    return{
        "user":"Mohit",
        "age":"29",
        "phone no": "8342860084"
    }

#Dynamic routs
@new.get("/user/{user_id}")
def get_user(user_id:int):
    return {"user_id":user_id}


#Query parameters
@new.get("/emp")
def emp(name):
    return{"Name":name}


#Default values
@new.get("/products")
def prod(limit: int=10):
    return {"Limit": limit}


@new.get("/items")
def value(name: str= None, price: int=0):
    return {
        "Name": name ,
        "Price": price
    }

@new.post("/create-user")
def create_user(user:User):
    return{
        "message":"User Created Successfully",
        "data":user
    }



