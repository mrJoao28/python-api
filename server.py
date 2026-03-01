from fastapi import FastAPI
from pydantic import BaseModel
import pymongo
from dotenv import load_dotenv
import os
app = FastAPI()
load_dotenv()
client = pymongo.MongoClient(os.getenv("URL"))
db = client["to-do-list"]
collection = db["tasks"]



class Task(BaseModel):
    task_name:str
    description:str |None = None
    is_completed:bool |None=False



@app.get("/get-all-tasks")
async def get_all_tasks():
    tasks = []
    try:
        for task in  collection.find():
            task["_id"]= str(task["_id"])
            tasks.append(task)
        return tasks
    except Exception as e:
        return e
    

@app.get("/get-one-task/{name}")
async def get_one_task(name:str):
    try:
        found_task =  collection.find_one({"task_name":name})
        found_task["_id"] = str(found_task["_id"])
        return found_task
    except Exception as e:
        return e

@app.patch("/update-one-task/{name}/{completed}")
async def get_one_task(name:str, completed:bool):
    try:
        update_task =   collection.update_one({"task_name":name},{"$set":{"is_completed":completed}})
        update_task["_id"] = str(update_task["_id"])
        return update_task
    except Exception as e:
        return e

@app.get("/delete-one-task/{name}")
async def get_one_task(name:str):
    try:
        collection.find_one_and_delete({"task_name":name})
        return "task deleted"
    except Exception as e:
        return e



@app.post("/new-task")
async def create_task(task:Task):
    try:
        new_task=  collection.insert_one(task.model_dump(exclude_none=True))
        new_task["_id"] = str(new_task["_id"])
        return new_task
    except Exception as e:
        return e
    
