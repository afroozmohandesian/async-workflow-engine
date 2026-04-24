import asyncio

class Executor:
    def __init__(self, graph):
        self.graph = graph
        self.completed = set()
        self.results = {}

    async def execute(self):
        while len(self.completed) < len(self.graph.tasks):

            ready_tasks = self.graph.get_ready_tasks(self.completed)

            if not ready_tasks:
                raise Exception("Circular dependency detected!")

            coroutines = [task.run() for task in ready_tasks]

            results = await asyncio.gather(*coroutines, return_exceptions=True)

            for task, result in zip(ready_tasks, results):
                if isinstance(result, Exception):
                    print(f"[FAIL] {task.name}")
                    raise result
                else:
                    self.completed.add(task.name)
                    self.results[task.name] = result

        print("\n✅ All tasks completed")
        print("Results:", self.results)