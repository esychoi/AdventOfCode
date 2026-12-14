from typing import Callable


def read_input(filepath: str, map_function: Callable = None) -> list[str]:
    with open(filepath, "r", encoding="utf-8") as f:
        return [map_function(line.strip()) if map_function else line.strip() for line in f.readlines()]


def read_input_raw(filepath: str) -> list[str]:
    with open(filepath, "r", encoding="utf-8") as f:
        return [line for line in f.readlines()]
