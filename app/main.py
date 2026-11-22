from fastapi import FastAPI,HTTPException
from app.schemas import usercreate,userout

app= FastAPI(title="Expenditure Splitter")

users=[]
new_user_id=1

@app.post("/users", response_model=userout,status_code=201)
def create_user(user:usercreate):
    global new_user_id
    new_user={"id":new_user_id,"name":user.name,"email":user.email}
    users.append(new_user)
    new_user_id+=1
    return new_user

@app.get("/users/{user_id}",response_model=userout)
def get_user(user_id:int):
    for user in users:
        if user["id"] == user_id:
            return user
    raise HTTPException(status_code=404, detail="User not found")

@app.get("/")
def root():
    return {"message": "Welcome to the Expenditure Splitter API!"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}