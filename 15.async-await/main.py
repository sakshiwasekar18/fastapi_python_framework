import asyncio
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def home():
    return {
        "message": "Async API"
    }


async def task1():
    print("Task 1 started")
    await asyncio.sleep(5)
    print("Task 1 finished")
    return "Task 1 Done"


async def task2():
    print("Task 2 started")
    await asyncio.sleep(2)
    print("Task 2 finished")
    return "Task 2 Done"


@app.get("/test")
async def test():

    result = await asyncio.gather(task1(), task2())

    return {
        "result": result
    }

