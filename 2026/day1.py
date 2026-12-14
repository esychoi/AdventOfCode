from collections import Counter
from math import prod

from utils import read_input

if __name__ == "__main__":
    ids = read_input("input.txt", map_function=int)
    ids_counter = Counter(ids)

    # Part 1
    top3 = ids_counter.most_common(3)
    print("Part 1:", prod(i for i, _ in top3))

    # Part 2
    inversetop3 = Counter({i: -c for i, c in ids_counter.items()}).most_common(3)
    print("Part 2:", prod(i for i, _ in inversetop3))
