# Version 1


def get_input(path="") -> str:
    file = open(path, "r")
    input = file.read().strip()
    file.close()

    return input


MAPS_WITH_ONE_SQUARE = shapes = [
    """\
#...#
.....
.....
.....
#...#""",
    """\
.#..#
.....
.....
.#..#
.....""",
    """\
.....
.....
.##..
.##..
.....""",
    """\
#.###
.##.#
##.##
.#.#.
.##.#""",
]

MAPS_WITH_TWO_SQUARES = [
    """\
#..#
.##.
.##.
#..#""",
    """\
#...#
.....
..#.#
.....
#.#.#""",
    """\
#...#..
.......
..#...#
.......
#...#..
.......
..#...#""",
    """\
.##..
.##.#
.....
#.##.
..##.""",
]

MAPS_WITH_FIVE_SQUARES = [
    """\
#.#.#
.....
#.#.#
.....
#.#.#""",
]
MAPS_WITH_THIRTY_SQUARES = [
    """\
#####
#####
#####
#####
#####""",
]

TREE_CHAR = "#"


def get_number_of_squares(map: str) -> int:
    map_grid = [list(row) for row in map.split("\n")]
    total = 0

    for y, row in enumerate(map_grid):
        for x, col in enumerate(row):
            if col != TREE_CHAR:
                continue

            for x_end, col_end in enumerate(row[x + 1 :]):
                if col_end != TREE_CHAR:
                    continue
                x_end_index = x + x_end + 1
                width = x_end_index - x
                end_row = map_grid[y + width : y + width + 1]

                if (
                    len(end_row)
                    and end_row[0][x] == TREE_CHAR
                    and end_row[0][x_end_index] == TREE_CHAR
                ):
                    total = total + 1

    return total


def check_example_solution() -> None:
    for map in MAPS_WITH_ONE_SQUARE:
        assert get_number_of_squares(map) == 1
    for map in MAPS_WITH_TWO_SQUARES:
        assert get_number_of_squares(map) == 2
    for map in MAPS_WITH_FIVE_SQUARES:
        assert get_number_of_squares(map) == 5
    for map in MAPS_WITH_THIRTY_SQUARES:
        assert get_number_of_squares(map) == 30


def get_solution() -> None:
    map = get_input("./input.txt")

    print(f"Part 1 solution: {get_number_of_squares(map)}")


check_example_solution()
get_solution()
