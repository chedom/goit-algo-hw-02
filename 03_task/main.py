from stack import Stack

BRACKETS = {'(', ')', '{', '}', '[', ']'}
BRACKETS_PAIRS = {
    '(': ')',
    '{': '}',
    '[': ']',
}

OPEN_BRACKETS = set[str](BRACKETS_PAIRS.keys())
CLOSE_BRACKETS = set[str](BRACKETS_PAIRS.values())


def is_symmetric(val: str) -> bool:
    s = Stack()

    for ch in val:
        if ch not in BRACKETS:
            continue  # not brackets, skip

        if ch in OPEN_BRACKETS:  # add charachter to the stack
            s.push(ch)
            continue
        # handle close bracket
        prev_bracket = s.pop()
        if prev_bracket is None:
            return False  # no open bracket

        if prev_bracket not in OPEN_BRACKETS:
            return False  # previous bracket is also `close`

        expected_close_bracket = BRACKETS_PAIRS.get(prev_bracket)
        if expected_close_bracket != ch:
            return False  # close and open brackets are not matches

    # it means that all brackets have been checked
    return s.is_empty()


def main():
    while True:
        try:
            str_to_check = input("Enter string to check:")

            if is_symmetric(str_to_check):
                print(f"{str_to_check}: Симетрично")
            else:
                print(f"{str_to_check}: Несиметрично")
        except KeyboardInterrupt:
            print("Exit from the program")
            return


if __name__ == "__main__":
    main()
