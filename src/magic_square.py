"""Entity — grid structure (no validation logic)."""

from typing import TypeAlias

Grid: TypeAlias = list[list[int]]


class Cell:
    ...


class MagicSquare:
    grid: Grid
