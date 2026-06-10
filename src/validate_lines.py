"""Control — 10-line constraint command."""

from typing import Literal, TypedDict

from magic_square import Grid

Status = Literal["pass", "fail", "incomplete"]


class ValidateLinesResult(TypedDict):
    status: Status
    failed_lines: list[str]


def validate_lines(grid: Grid) -> ValidateLinesResult:
    ...
