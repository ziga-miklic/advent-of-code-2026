# Version 2 (after cleanup)

import math


def get_input(path="") -> list[int]:
    if not path:
        return []

    file = open(path, "r")
    ids_raw = file.read().strip().split("\n")
    file.close()

    return [int(id) for id in ids_raw]


def get_sorted_ids(all_ids: list[int]) -> list[tuple[int, int]]:
    counts = {}

    for id in all_ids:
        counts[id] = counts.get(id, 0) + 1

    return sorted(counts.items(), key=lambda item: item[1], reverse=True)


def get_top_three_product(ids: list[tuple[int, int]]) -> int:
    return math.prod([id for id, _ in ids[0:3]])


def get_bottom_three_product(ids: list[tuple[int, int]]) -> int:
    return math.prod([id for id, _ in ids[-3:]])


def check_example_solution() -> None:
    all_ids = get_input("./example.txt")
    sorted_ids = get_sorted_ids(all_ids)

    assert get_top_three_product(sorted_ids) == 186276
    assert get_bottom_three_product(sorted_ids) == 193050


def get_solution() -> None:
    all_ids = get_input("./input.txt")
    sorted_ids = get_sorted_ids(all_ids)

    print(
        f"Part 1 solution: {get_top_three_product(sorted_ids)}\nPart 2 solution: {get_bottom_three_product(sorted_ids)}"
    )


check_example_solution()
get_solution()
