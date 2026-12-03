# advent of code 2026
# day 1

from pathlib import Path
import re

class Index: 
    """Represents a list of container IDs"""

    def __init__(
            self,
            ids: list[int]
    ) -> None:
        self.ids = ids

    def tabulate_ids(
            self
    ) -> None:
        """Get the count of each ID in the list"""
        self.id_counts = {id_: self.ids.count(id_) for id_ in set(self.ids)}

    def get_head_product(
            self
    ) -> int:
        """Get the product of the three most common IDs"""
        sorted_ids = sorted(self.id_counts.items(), key=lambda x: x[1], reverse=True)
        return sorted_ids[0][0] * sorted_ids[1][0] * sorted_ids[2][0]

    def get_tail_product(
            self
    ) -> int:
        """Get the product of the three least common IDs"""
        sorted_ids = sorted(self.id_counts.items(), key=lambda x: x[1])
        return sorted_ids[0][0] * sorted_ids[1][0] * sorted_ids[2][0]


def read_input(file_path: str | Path = "input.txt") -> list[int]:
    """Parse and validate instructions from the input file."""
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Input file not found: {path}")

    content = path.read_text().strip()
    if not content:
        raise ValueError(f"Input file is empty: {path}")

    ids = content.splitlines()

    if not all(re.match(r"\d+", id) for id in ids):
        raise ValueError(
            f"Unexpected input format in {path}. "
            "Expected each line to contain exactly a number."
        )

    return [int(id) for id in ids]


def main() -> None:
    ids = read_input(
        "./solutions/2026/day-01/input.txt"
    )
    index = Index(ids)
    index.tabulate_ids()
    part1 = index.get_head_product()

    print(f"Part 1: {part1}")

    part2 = index.get_tail_product()
    print(f"Part 2: {part2}")


if __name__ == "__main__":
    main()
