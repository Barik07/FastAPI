from fastapi import FastAPI,Depends,Header,HTTPException

app = FastAPI()

def verify_token(token: str = Header(None)):
    if token != "mysecrettoken":
        raise HTTPException(status_code=400, detail="Token header invalid")
    return {
        "user":"Authorized User"
    }


@app.get("/secure-data")
def secure_data(data=Depends(verify_token)):
    return {
        "message": "This is secure data",
        "data": data
    }

# def common_logic():
#     return {"message": "Common logic executed"}


# @app.get("/home")
# def home(data= Depends(common_logic)):
#     return data



#Reusable logic using Depends

# def get_common_logic():
#     return {"user": "Biswajit"}


# @app.get("/profile")
# def profile(data=Depends(get_common_logic)):
#     return data


# @app.get("/dashboard")
# def dashboard(data=Depends(get_common_logic)):
#     return data