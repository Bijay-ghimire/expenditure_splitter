from fastapi import FastAPI,HTTPException
from app.schemas import usercreate,userout,groupcreate,groupout

app= FastAPI(title="Expenditure Splitter")

users=[]
new_user_id=1
groups=[]
new_group_id=1

#User endpoints
@app.post("/users", response_model=userout,status_code=201)
def create_user(user:usercreate):
    global new_user_id
    new_user={"id":new_user_id,"name":user.name,"email":user.email}
    users.append(new_user)
    new_user_id+=1
    return new_user

@app.get("/users", response_model=list[userout])
def list_users():
    return users

@app.get("/users/{user_id}",response_model=userout)
def get_user(user_id:int):
    for user in users:
        if user["id"] == user_id:
            return user
    raise HTTPException(status_code=404, detail="User not found")



#Group endpoints
@app.post("/groups",response_model=groupout,status_code=201)
def create_group(group:groupcreate):
    global new_group_id

    for member_id in group.member_ids:
        found=False
        for user in users:
            if user["id"] == member_id:
                found=True
        if not found:
            raise HTTPException(status_code=404, detail=f"User {member_id} not found")

    new_group={"id":new_group_id,"name":group.name,"member_ids":group.member_ids}
    groups.append(new_group)
    new_group_id+=1
    return new_group

@app.get("/groups", response_model=list[groupout])
def list_groups():
    return groups

@app.get("/groups/{group_id}", response_model=groupout)
def get_group(group_id:int):
    for group in groups:
        if group["id"] == group_id:
            return group
    raise HTTPException(status_code=404, detail="Group not found")


#Default endpoints
@app.get("/")
def root():
    return {"message": "Welcome to the Expenditure Splitter API!"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}