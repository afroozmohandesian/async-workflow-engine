import asyncio
from src.task import Task
from src.graph import TaskGraph
from src.executor import Executor

# fake async jobs
async def fetch_data():
    await asyncio.sleep(2)
    return "data fetched"

async def process_data():
    await asyncio.sleep(1)
    return "data processed"

async def train_model():
    await asyncio.sleep(2)
    return "model trained"

async def evaluate():
    await asyncio.sleep(1)
    return "evaluation done"

def build_graph():
    graph = TaskGraph()

    t1 = Task("fetch", fetch_data)
    t2 = Task("process", process_data, dependencies=["fetch"])
    t3 = Task("train", train_model, dependencies=["process"])
    t4 = Task("evaluate", evaluate, dependencies=["train"])

    graph.add_task(t1)
    graph.add_task(t2)
    graph.add_task(t3)
    graph.add_task(t4)

    return graph

async def main():
    graph = build_graph()
    executor = Executor(graph)
    await executor.execute()

if __name__ == "__main__":
    asyncio.run(main())