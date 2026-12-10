"""An N x N board and its lines, with no game flow: what cells are called, who has a line,
which cells win at once. Cells are named like a spreadsheet: column letter, row number (B2)."""
from __future__ import annotations

from string import ascii_uppercase

EMPTY = "."


class Board:
    def __init__(self, size: int, k: int) -> None:
        if not 3 <= size <= 26:
            raise ValueError(f"size must be 3 to 26, got {size}")
        if not 3 <= k <= size:
            raise ValueError(f"k must be 3 to size ({size}), got {k}")
        self.size, self.k = size, k
        self.cells = [[EMPTY] * size for _ in range(size)]

    # --- names ----------------------------------------------------------------

    def name(self, row: int, col: int) -> str:
        return f"{ascii_uppercase[col]}{row + 1}"

    def parse(self, cell: str) -> tuple[int, int]:
        col, row = ascii_uppercase.index(cell[0]), int(cell[1:]) - 1
        if not (0 <= row < self.size and 0 <= col < self.size):
            raise ValueError(f"{cell} is not on a {self.size}x{self.size} board")
        return row, col

    # --- state ------------------------------------------------------------------

    def get(self, cell: str) -> str:
        r, c = self.parse(cell)
        return self.cells[r][c]

    def place(self, cell: str, mark: str) -> None:
        r, c = self.parse(cell)
        if self.cells[r][c] != EMPTY:
            raise ValueError(f"{cell} is taken")
        self.cells[r][c] = mark

    def empty(self) -> list[str]:
        """Empty cells, row by row (A1, B1, C1, A2, ...)."""
        return [self.name(r, c) for r in range(self.size) for c in range(self.size) if self.cells[r][c] == EMPTY]

    def full(self) -> bool:
        return not self.empty()

    def lines(self) -> list[list[str]]:
        """Every run of k cells in a row: across, down and both diagonals."""
        n, k, out = self.size, self.k, []
        for r in range(n):
            for c in range(n):
                for dr, dc in ((0, 1), (1, 0), (1, 1), (1, -1)):
                    end_r, end_c = r + dr * (k - 1), c + dc * (k - 1)
                    if 0 <= end_r < n and 0 <= end_c < n:
                        out.append([self.name(r + dr * i, c + dc * i) for i in range(k)])
        return out

    def winning_line(self, mark: str) -> list[str] | None:
        for line in self.lines():
            if all(self.get(cell) == mark for cell in line):
                return line
        return None

    def winning_cells(self, mark: str) -> list[str]:
        """Empty cells where `mark` would complete a line right now."""
        out = set()
        for line in self.lines():
            marks = [self.get(cell) for cell in line]
            if marks.count(mark) == self.k - 1 and marks.count(EMPTY) == 1:
                out.add(line[marks.index(EMPTY)])
        return sorted(out, key=lambda cell: self.parse(cell))

    def render(self) -> str:
        """The board as text, with column letters on top and row numbers on the left."""
        width = len(str(self.size))
        head = " " * (width + 1) + " ".join(ascii_uppercase[: self.size])
        rows = [f"{r + 1:>{width}} " + " ".join(self.cells[r]) for r in range(self.size)]
        return "\n".join([head, *rows])
