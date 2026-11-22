from pydantic import BaseModel, EmailStr, Field

class usercreate(BaseModel):
    name:str
    email:EmailStr

class userout(BaseModel):
    id:int
    name:str
    email:EmailStr

    