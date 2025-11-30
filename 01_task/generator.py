class Generator:
    def __init__(self) -> None:
        self.__last_id: 0 = 0

    def generate(self) -> int:
        self.__last_id += 1
        return self.__last_id
