import asyncio

class Task:
    def __init__(self, name, func, dependencies=None, retries=1):
        self.name = name
        self.func = func
        self.dependencies = dependencies or []
        self.result = None
        self.retries = retries

    async def run(self):
        attempt = 0

        while attempt <= self.retries:
            try:
                print(f"[START] {self.name} (attempt {attempt+1})")
                self.result = await self.func()
                print(f"[DONE] {self.name}")
                return self.result

            except Exception as e:
                print(f"[ERROR] {self.name}: {e}")
                attempt += 1
                await asyncio.sleep(1)

        raise Exception(f"Task {self.name} failed after retries")