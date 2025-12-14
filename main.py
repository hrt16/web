from fastapi import FastAPI
app= FastAPI()
data =[10,200]
@app.get("/")
def greet():
    return "Welcome"
@app.get("/data")
def show_data():
    return data
@app.post("/")
def get_data(n:int):
    data.append(n)