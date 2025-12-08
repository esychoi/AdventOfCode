def read_input(filepath: str) -> list[str]:
    with open(filepath, "r", encoding="utf-8") as f:
        return [line.strip() for line in f.readlines()]


def read_input_raw(filepath: str) -> list[str]:
    with open(filepath, "r", encoding="utf-8") as f:
        return [line for line in f.readlines()]
