import time
from pathlib import Path

from tqdm import tqdm

from ..calculator import Calculator


class FileCalculator(Calculator):
    def __init__(
        self, path: Path = Path(__file__).parent / "nums.csv", expected_lines: int = 3
    ) -> None:
        self.path = path
        self.expected_lines = expected_lines

    def add_file(self) -> int | None:
        total: int = 0
        with open(self.path) as f:
            for line in tqdm(
                f, total=self.expected_lines, desc="Summing lines in file"
            ):
                time.sleep(2)
                total += int(line)
        return total
