from typing import Callable


class Task:
    """
    Task class represents a task to be executed.
    """
    def __init__(self, id: int, job: Callable) -> None:
        self.id: int = id
        self.job: Callable = job

    def execute(self) -> None:
        """
        Execute the task.
        """
        self.job()
