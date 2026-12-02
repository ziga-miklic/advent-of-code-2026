# Version 1


def get_input(path="") -> str:
    file = open(path, "r")
    input = file.read().strip()
    file.close()

    return input


WAYPOINTS = "roygbv"


def find_next_waypoint_position(
    current_position: int, next_waypoint: str
) -> tuple[int, int]:
    steps = 0
    starting_position = current_position + 1
    for index, waypoint in enumerate(WAYPOINTS[starting_position:]):
        steps += 1
        if waypoint == next_waypoint:
            return (starting_position + index, steps)
    for index, waypoint in enumerate(WAYPOINTS):
        steps += 1
        if waypoint == next_waypoint:
            return (index, steps)
    return (-1, -1)


def get_total_steps(program: str) -> int:
    current_position = 0
    total_steps = 0

    for next_waypoint in program:
        (next_position, steps) = find_next_waypoint_position(
            current_position=current_position,
            next_waypoint=next_waypoint,
        )

        total_steps += steps
        current_position = next_position

    return total_steps


def get_current_most_optimal_color(program, current_position):
    current_most_optimal_colors = (
        WAYPOINTS[current_position]
        + WAYPOINTS[0:current_position][::-1]
        + WAYPOINTS[current_position + 1 :][::-1]
    )

    for color in current_most_optimal_colors:
        if color in program:
            return color

    return ""


def get_furthest_distance(program: str) -> int:
    current_position = 0
    total_steps = 0
    program_still_to_execute = program

    while len(program_still_to_execute) > 0:
        most_optimal_color = get_current_most_optimal_color(
            program_still_to_execute, current_position
        )

        program_still_to_execute = program_still_to_execute.replace(
            most_optimal_color, "", 1
        )

        (next_position, steps) = find_next_waypoint_position(
            current_position, most_optimal_color
        )

        total_steps += steps
        current_position = next_position

    return total_steps


def check_example_solution() -> None:
    assert get_total_steps("obbvb") == 16
    assert get_total_steps("vbgyor") == 30
    assert get_total_steps("vvvvvv") == 35

    assert get_furthest_distance("rybryb") == 32
    assert get_furthest_distance("vrvbvg") == 33
    assert get_furthest_distance("groovyyoyo") == 55
    assert get_furthest_distance("roygbvroygbvroygbv") == 103


def get_solution() -> None:
    program = get_input("./input.txt")

    print(
        f"Part 1 solution: {get_total_steps(program)}, Part 2 solution: {get_furthest_distance(program)}"
    )


check_example_solution()
get_solution()
