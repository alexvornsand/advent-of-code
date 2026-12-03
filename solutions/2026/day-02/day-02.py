# advent of code 2026
# day 2

from pathlib import Path
import re

class Robot: 
    """Represents a robot navigating a path of instructions"""

    def __init__(
            self,
            program: list[str],
            map_sequence: list[str] = ["r", "o", "y", "g", "b", "v"],
    ) -> None:
        self.program = program
        self.map_sequence = map_sequence

    def _take_step(
            self,
            position,
            destination
    ) -> int:
        dest_index = self.map_sequence.index(destination)
        current_index = self.map_sequence.index(position)
        steps = (dest_index - current_index - 1) % len(self.map_sequence) + 1
        return steps

    def _sort_program(
            self
    ) -> list[str]:
        sorted_program = []
        for pos in [self.map_sequence[0]] + self.map_sequence[1::][::-1]:
            sorted_program += [pos] * self.program.count(pos)
        return sorted_program

    def run_program(
            self,
            sorted=False
    ) -> int:
        if sorted:
            program = [self.map_sequence[0]] + self._sort_program()
        else:
            program = [self.map_sequence[0]] + self.program
        steps_taken = 0
        for i in range(len(program) - 1):
            steps_taken += self._take_step(program[i], program[i+1])
        return steps_taken

def read_input(file_path: str | Path = "input.txt") -> list[int]:
    """Parse and validate instructions from the input file."""
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Input file not found: {path}")

    content = path.read_text().strip()
    if not content:
        raise ValueError(f"Input file is empty: {path}")

    program = [step for step in content.strip()]

    if not all(re.match(r"[roygbv]", step) for step in program):
        raise ValueError(
            f"Unexpected input format in {path}. "
            "Expected each line to contain exactly a roygbv."
        )

    return program


def main() -> None:
    program = read_input(
        "./solutions/2026/day-02/input.txt"
    )
    robot = Robot(program)
    part1 = robot.run_program()

    print(f"Part 1: {part1}")


    part2 = robot.run_program(sorted=True)
    print(f"Part 2: {part2}")


if __name__ == "__main__":
    main()


["1", "2", "3", "4", "5"][1::][::-1]