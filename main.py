

from fastapi import FastAPI

app=FastAPI()



@app.get("/home/{name}")
def welcome(name:str):
    return {"message":f"hello, {name}"}