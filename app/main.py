from fastapi import FastAPI,HTTPException,Depends
from sqlalchemy.orm import Session
from app.schemas import usercreate,userout,groupcreate,groupout,ExpenseCreate,ExpenseOut,BalanceOut
from app.database import engine,Base,get_db
from app import models
app= FastAPI(title="Expenditure Splitter")

Base.metadata.create_all(bind=engine)



#User endpoints
@app.post("/users", response_model=userout,status_code=201)
def create_user(user:usercreate, db:Session=Depends(get_db)):
    new_user=models.User(name=user.name,email=user.email)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@app.get("/users", response_model=list[userout])
def list_users(db:Session=Depends(get_db)):
    return db.query(models.User).all()

@app.get("/users/{user_id}",response_model=userout)
def get_user(user_id:int, db:Session=Depends(get_db)):
    user=db.query(models.User).filter(models.User.id == user_id).first()
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user



#Group endpoints
@app.post("/groups",response_model=groupout,status_code=201)
def create_group(group:groupcreate, db:Session=Depends(get_db)):
    new_group=models.Group(name=group.name)

    for member_id in set(group.member_ids):
        user=db.query(models.User).filter(models.User.id == member_id).first()
        if user is None:
            raise HTTPException(status_code=404, detail=f"User {member_id} not found")
        new_group.members.append(user)

    db.add(new_group)
    db.commit()
    db.refresh(new_group)
    return new_group

@app.get("/groups", response_model=list[groupout])
def list_groups(db:Session=Depends(get_db)):
    return db.query(models.Group).all()

@app.get("/groups/{group_id}", response_model=groupout)
def get_group(group_id:int, db:Session=Depends(get_db)):
    group=db.query(models.Group).filter(models.Group.id == group_id).first()
    if group is None:
        raise HTTPException(status_code=404, detail="Group not found")
    return group
#Expense endpoints
@app.post("/groups/{group_id}/expenses", response_model=ExpenseOut, status_code=201)
def create_expense(group_id:int, expense:ExpenseCreate, db:Session=Depends(get_db)):
    group=db.query(models.Group).filter(models.Group.id == group_id).first()
    if group is None:
        raise HTTPException(status_code=404, detail="Group not found")

    if expense.paid_by not in group.member_ids:
        raise HTTPException(status_code=400, detail="User is not a member of the group")

    new_expense=models.Expense(group_id=group_id,description=expense.description,amount=expense.amount,paid_by=expense.paid_by)
    db.add(new_expense)
    db.commit()
    db.refresh(new_expense)
    return new_expense

@app.get("/groups/{group_id}/expenses", response_model=list[ExpenseOut])
def list_expenses(group_id:int, db:Session=Depends(get_db)):
    group=db.query(models.Group).filter(models.Group.id == group_id).first()
    if group is None:
        raise HTTPException(status_code=404, detail="Group not found")

    return db.query(models.Expense).filter(models.Expense.group_id == group_id).all()

#Balance endpoint
@app.get("/groups/{group_id}/balances", response_model=list[BalanceOut])
def get_balances(group_id:int, db:Session=Depends(get_db)):
    group=db.query(models.Group).filter(models.Group.id == group_id).first()
    if group is None:
        raise HTTPException(status_code=404, detail="Group not found")

    group_expenses=db.query(models.Expense).filter(models.Expense.group_id == group_id).all()

    total=0
    for e in group_expenses:
        total+=e.amount

    share=total/len(group.members)

    result=[]
    for user in group.members:
        paid=0
        for e in group_expenses:
            if e.paid_by == user.id:
                paid+=e.amount
        result.append({
            "user_id":user.id,
            "name":user.name,
            "paid":round(paid,2),
            "share":round(share,2),
            "balance":round(paid-share,2),
        })
    return result
#Default endpoints
@app.get("/")
def root():
    return {"message": "Welcome to the Expenditure Splitter API!"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}