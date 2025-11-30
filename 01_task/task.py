from typing import Callable


class Task:
    def __init__(self, id: int, job: Callable) -> None:
        self.id: int = id
        self.job: Callable = job

    def execute(self) -> None:
        self.job()