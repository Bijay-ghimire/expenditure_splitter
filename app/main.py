from fastapi import FastAPI

app= FastAPI(title="Expenditure Splitter")

@app.get("/")
def root():
    return {"message": "Welcome to the Expenditure Splitter API!"}