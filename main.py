from fastapi import FastAPI,HTTPException,Request
from fastapi.responses import JSONResponse

app = FastAPI()
class UserNotFoundException(Exception):
    def __init__(self, name: str):
        self.name = name


@app.exception_handler(UserNotFoundException)
def user_not_found_exception_handler(request, exc: UserNotFoundException):
    return JSONResponse(
        status_code=404,
        content={"message": f"User '{exc.name}' not found."},
    )


@app.get("/user/{name}")
def get_user(name: str):
    if name != "Biswajit":
        raise UserNotFoundException(name)
    return {"name": name, "age": 25}

# @app.get("/user/{user_id}")
# def get_user(user_id:int):
#     if user_id !=1:
#         raise HTTPException(status_code=404, detail="User not found")
#     return {"user_id": user_id, "name": "Biswajit"}