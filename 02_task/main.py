from collections import deque
import re


def is_palindrom(val: str) -> bool:
    if len(val) <= 1:
        return True

    d = deque(ch for ch in val)

    while len(d) > 1:
        if d.popleft() != d.pop():
            return False

    return True


def normalize(val: str) -> str:
    return re.sub(r"\s+", "", val.casefold())


def main():
    while True:
        try:
            str_to_check = input("Enter palindrom to check:")

            if is_palindrom(normalize(str_to_check)):
                print(f"{str_to_check} is a palindrom")
            else:
                print(f"{str_to_check} is not a palindrom")
        except KeyboardInterrupt:
            print("Exit from the program")
            return


if __name__ == "__main__":
    main()
