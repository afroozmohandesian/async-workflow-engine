from fastapi import FastAPI
import asyncio
from src.task import Task
from src.graph import TaskGraph
from src.executor import Executor

app = FastAPI()

# sample async tasks
async def task_a():
    await asyncio.sleep(1)
    return "Task A done"

async def task_b():
    await asyncio.sleep(1)
    return "Task B done"

def build_graph():
    graph = TaskGraph()

    t1 = Task("A", task_a)
    t2 = Task("B", task_b, dependencies=["A"])

    graph.add_task(t1)
    graph.add_task(t2)

    return graph

@app.get("/")
def root():
    return {"message": "Async Workflow Engine API"}

@app.post("/run")
async def run_workflow():
    graph = build_graph()
    executor = Executor(graph)

    await executor.execute()

    return {
        "status": "completed",
        "results": executor.results
    }