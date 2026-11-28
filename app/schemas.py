from pydantic import BaseModel, ConfigDict, EmailStr, Field

class usercreate(BaseModel):
    name:str
    email:EmailStr

class userout(BaseModel):
    
    model_config = ConfigDict(from_attributes=True)
    id:int
    name:str
    email:EmailStr
    
class groupcreate(BaseModel):
    name:str
    member_ids:list[int]

class groupout(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id:int
    name:str
    member_ids:list[int]

class ExpenseCreate(BaseModel):
    description: str
    amount: float = Field(gt=0)
    paid_by: int


class ExpenseOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    group_id: int
    description: str
    amount: float
    paid_by: int    
class BalanceOut(BaseModel):
    user_id: int
    name: str
    paid: float
    share: float
    balance: float    