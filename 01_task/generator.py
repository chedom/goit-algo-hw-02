class Generator:
    """
    Generator class generates unique IDs for tasks.
    """
    def __init__(self) -> None:
        self.__last_id: int = 0

    def generate(self) -> int:
        """
        Generate a monotonic increasing ID.
        """
        self.__last_id += 1
        return self.__last_id
