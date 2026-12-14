import argparse
from collections import Counter

from utils import read_input

WAYPOINTS_PATTERN = "roygbv"
N_WAYPOINTS = len(WAYPOINTS_PATTERN)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("part", type=int, choices=[1, 2])
    args = parser.parse_args()

    program = read_input("input.txt")[0]

    # Part 1
    if args.part == 1:
        MAX_STEP_DISTANCE = N_WAYPOINTS + 1

        total_distance = 0
        current_position = 0

        for instruction in program:
            for i in range(1, MAX_STEP_DISTANCE):
                step_position = (current_position + i) % N_WAYPOINTS
                if WAYPOINTS_PATTERN[step_position] == instruction:
                    total_distance += i
                    current_position = step_position
                    break

        print("Part 1:", total_distance)

    # Part 2
    if args.part == 2:
        # Construct furthest waypoints list map:
        furthest_waypoints_map = {}
        for i, w in enumerate(WAYPOINTS_PATTERN):
            furthest_waypoints_map[w] = w + WAYPOINTS_PATTERN[:i][::-1] + WAYPOINTS_PATTERN[i + 1 :][::-1]

        # Analyse input
        instruction_counter = Counter(program)

        # Calculate total distance
        last_waypoint = "r"
        total_distance = 0
        for _ in range(len(program)):
            for j, next_waypoint in enumerate(furthest_waypoints_map[last_waypoint]):
                if (c := instruction_counter[next_waypoint]) > 0:
                    last_waypoint = next_waypoint
                    instruction_counter[next_waypoint] = instruction_counter[next_waypoint] - 1
                    total_distance += 6 - j
                    break

        print("Part 2:", total_distance)
