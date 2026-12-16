"""Exact game values by minimax (negamax with a cache): the strongest possible play.

value(board, mark) is the result with perfect play from both sides, for the player `mark`
who is to move: +1 win, 0 draw, -1 loss. Exact, so it is practical for 3x3 only (a few thousand
positions); larger boards have far too many.
"""
from __future__ import annotations

from functools import lru_cache

from experiments.tic_tac_toe.simulation_setup.board import Board

MAX_CELLS = 9  # 3x3; a 4x4 board would take minutes to hours in pure Python


def other(mark: str) -> str:
    return "O" if mark == "X" else "X"


def solvable(board: Board) -> bool:
    return board.size * board.size <= MAX_CELLS


def _key(board: Board) -> str:
    return "".join("".join(row) for row in board.cells)


def _board(key: str, size: int, k: int) -> Board:
    b = Board(size, k)
    b.cells = [list(key[r * size:(r + 1) * size]) for r in range(size)]
    return b


@lru_cache(maxsize=None)
def _solve(key: str, size: int, k: int, mark: str) -> tuple[int, int]:
    """(value, plies to the end) for `mark` to move, with perfect play. Of equal values a
    player prefers the quicker win and the slower loss."""
    b = _board(key, size, k)
    if b.winning_line(other(mark)):
        return -1, 0
    empty = b.empty()
    if not empty:
        return 0, 0
    best: tuple[int, int] | None = None
    for cell in empty:
        r, c = b.parse(cell)
        child = key[: r * size + c] + mark + key[r * size + c + 1:]
        v, plies = _solve(child, size, k, other(mark))
        cand = (-v, plies + 1)
        if best is None or _better(cand, best):
            best = cand
    return best  # type: ignore[return-value]


def _better(a: tuple[int, int], b: tuple[int, int]) -> bool:
    if a[0] != b[0]:
        return a[0] > b[0]
    return a[1] < b[1] if a[0] > 0 else a[1] > b[1]  # win sooner, lose later


def value(board: Board, mark: str) -> int:
    """+1 / 0 / -1: what `mark`, to move, gets with perfect play from here."""
    return _solve(_key(board), board.size, board.k, mark)[0]


def move_values(board: Board, mark: str) -> dict[str, tuple[int, int]]:
    """For each empty cell: (value for `mark` after playing it, plies to the end)."""
    out = {}
    key = _key(board)
    for cell in board.empty():
        r, c = board.parse(cell)
        child = key[: r * board.size + c] + mark + key[r * board.size + c + 1:]
        v, plies = _solve(child, board.size, board.k, other(mark))
        out[cell] = (-v, plies + 1)
    return out


def best_moves(board: Board, mark: str) -> list[str]:
    """Every optimal cell (best value; the quickest win or slowest loss among them)."""
    mv = move_values(board, mark)
    top = max(mv.values(), key=lambda t: (t[0], -t[1] if t[0] > 0 else t[1]))
    return [cell for cell, t in mv.items() if t == top]



# --- depth-limited search for any board size --------------------------------------------
#
# Alpha-beta negamax with a transposition table and move ordering. With max_depth=None it
# searches to the end (exact; fine for 3x3, slow beyond). With max_depth=d it looks d moves
# ahead and scores the positions there with a heuristic: every line still open to one player
# counts for that player, more the fuller it is (10 ** marks), and a line holding both marks
# counts for no one. Wins score WIN minus the plies taken, so a quicker win is preferred.

WIN = 10**9


@lru_cache(maxsize=None)
def _lines(size: int, k: int) -> tuple[tuple[tuple[int, ...], ...], tuple[tuple[int, ...], ...]]:
    """All lines as cell indices, and for each cell the indices of the lines through it."""
    b = Board(size, k)
    lines = tuple(tuple(b.parse(c)[0] * size + b.parse(c)[1] for c in line) for line in b.lines())
    through = tuple(tuple(i for i, line in enumerate(lines) if cell in line) for cell in range(size * size))
    return lines, through


def _wins(cells: list[str], idx: int, mark: str, lines, through) -> bool:
    return any(all(cells[j] == mark for j in lines[i]) for i in through[idx])


def _heuristic(cells: list[str], mark: str, lines) -> int:
    opp, score = other(mark), 0
    for line in lines:
        mine = sum(cells[j] == mark for j in line)
        theirs = sum(cells[j] == opp for j in line)
        if mine and not theirs:
            score += 10 ** mine
        elif theirs and not mine:
            score -= 10 ** theirs
    return score


def _ordered(cells: list[str], size: int) -> list[int]:
    """Empty cells, nearest the centre first (good moves first means more pruning)."""
    mid = (size - 1) / 2
    empty = [i for i, c in enumerate(cells) if c == "."]
    return sorted(empty, key=lambda i: max(abs(i // size - mid), abs(i % size - mid)))


def _negamax(cells, size, lines, through, mark, depth, alpha, beta, ply, tt) -> int:
    key = ("".join(cells), mark)
    hit = tt.get(key)
    if hit is not None and hit[0] >= depth:
        d, v, flag = hit
        if flag == 0 or (flag < 0 and v <= alpha) or (flag > 0 and v >= beta):
            return v
    moves = _ordered(cells, size)
    if not moves:
        return 0
    if depth == 0:
        return _heuristic(cells, mark, lines)
    start, best = alpha, -WIN * 2
    for i in moves:
        cells[i] = mark
        if _wins(cells, i, mark, lines, through):
            v = WIN - ply - 1
        else:
            v = -_negamax(cells, size, lines, through, other(mark), depth - 1, -beta, -alpha, ply + 1, tt)
        cells[i] = "."
        if v > best:
            best = v
        alpha = max(alpha, v)
        if alpha >= beta:
            break
    flag = -1 if best <= start else (1 if best >= beta else 0)  # upper bound / lower bound / exact
    tt[key] = (depth, best, flag)
    return best


def search(board: Board, mark: str, max_depth: int | None = None) -> dict[str, int]:
    """Score of each empty cell for `mark` (higher is better), looking max_depth moves ahead
    (None: to the end of the game). Scores above WIN / 2 are forced wins, below -WIN / 2
    forced losses."""
    size = board.size
    lines, through = _lines(size, board.k)
    cells = [c for row in board.cells for c in row]
    depth = len(_ordered(cells, size)) if max_depth is None else max_depth
    tt: dict = {}
    out = {}
    for i in _ordered(cells, size):
        cells[i] = mark
        if _wins(cells, i, mark, lines, through):
            v = WIN - 1
        elif depth <= 1:
            v = -_heuristic(cells, other(mark), lines)
        else:
            v = -_negamax(cells, size, lines, through, other(mark), depth - 1, -WIN * 2, WIN * 2, 1, tt)
        cells[i] = "."
        out[board.name(i // size, i % size)] = v
    return out


def search_best(board: Board, mark: str, max_depth: int | None = None) -> list[str]:
    """The cells with the best search score."""
    scores = search(board, mark, max_depth)
    top = max(scores.values())
    return [c for c, v in scores.items() if v == top]
