from enum import Enum
from http.client import HTTPException
from urllib.request import HTTPPasswordMgrWithPriorAuth

from fastapi import FastAPI, Body

app = FastAPI()

tasks=[]
next_id=1

@app.post("/tasks")
def creae_task(
        title: str=Body(...),
        description: str = Body(None),
        status: str = Body(...)

):
    global next_id

    if not title:
        raise HTTPException(status_code=400, detail="No title")
    if status not in ["new", "in_progress", "done"]:
        raise HTTPException(status_code=400, detail="No title")

    new_task={
        "id":next_id,
        "title": title,
        "description": description,
        "status":status
    }
    tasks.append(new_task)
    next_id +=1
    return new_task

@app.get("/tasks")
def get_all_tasks():
    return tasks

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for t in tasks:
        if t["id"] == task_id:
            return t
    raise HTTPException(status_code=404, detail="No task was found(")
