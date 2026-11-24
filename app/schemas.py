from pydantic import BaseModel, EmailStr, Field

class usercreate(BaseModel):
    name:str
    email:EmailStr

class userout(BaseModel):
    id:int
    name:str
    email:EmailStr
    
class groupcreate(BaseModel):
    name:str
    member_ids=list[int]

class groupout(BaseModel):
    id:int
    name:str
    member_ids:list[int]
    