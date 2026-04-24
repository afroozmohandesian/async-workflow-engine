class TaskGraph:
    def __init__(self):
        self.tasks = {}

    def add_task(self, task):
        self.tasks[task.name] = task

    def get_ready_tasks(self, completed):
        return [
            task for task in self.tasks.values()
            if task.name not in completed
            and all(dep in completed for dep in task.dependencies)
        ]