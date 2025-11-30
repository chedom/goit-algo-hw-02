from queue import Queue
import random
import time

from task import Task
from generator import Generator


def generate_request(q: Queue[Task], id_generator: Generator) -> None:
    """
    Generate a task and add it to the queue.
    Simulate a time consuming task.
    """
    task_id = id_generator.generate()

    def job():
        execution_dur = random.randint(0, task_id % 5 + 1)
        print(f"Executing some time consuming task: {execution_dur}s")
        time.sleep(float(execution_dur))

    task = Task(task_id, job)
    q.put(task)


def process_request(q: Queue[Task]) -> None:
    """
    Process the requests in the queue.
    """
    while not q.empty():
        task = q.get()
        print(f"Task {task.id} will be executed")
        task.execute()
        print(f"Task {task.id} is completed\n")

    print("Queue is empty, waiting for new tasks")


def main():
    q = Queue[Task]()
    id_generator = Generator()

    while True:
        try:
            number_of_tasks = int(input("Enter number of tasks:"))
            if not number_of_tasks:
                return

            for _ in range(number_of_tasks):
                generate_request(q, id_generator)

            process_request(q)
        except ValueError:
            print("Please enter a valid integer.")
            continue
        except KeyboardInterrupt:
            print("Exit from the program")
            return


if __name__ == "__main__":
    main()
