from validate_lines import ValidateLinesResult, validate_lines


def test_diagonal_only_fail_reports_d1():
    """행·열·D2는 34, D1(↘)만 불일치 — Mom Test 대각 누락 패턴."""
    # Arrange
    grid = [
        [1, 1, 16, 16],
        [2, 15, 1, 16],
        [16, 2, 15, 1],
        [15, 16, 2, 1],
    ]

    # Act
    result = validate_lines(grid)

    # Assert
    assert result["status"] == "fail"
    assert result["failed_lines"] == ["D1"]


def test_row_sum_not_34_reports_failed_row():
    """10선 중 행 합 ≠ 34."""
    # Arrange
    grid = [
        [16, 3, 2, 12],  # R1 sum = 33
        [5, 10, 11, 8],
        [9, 6, 7, 12],
        [4, 15, 14, 1],
    ]

    # Act
    result = validate_lines(grid)

    # Assert
    assert result["status"] == "fail"
    assert "R1" in result["failed_lines"]


def test_partial_grid_with_blanks_is_incomplete():
    """빈 칸(0) 존재 — 슬라이드 예시 격자, 판정 보류."""
    # Arrange
    grid = [
        [16, 3, 2, 13],
        [5, 10, 11, 0],
        [9, 6, 0, 12],
        [4, 15, 14, 1],
    ]

    # Act
    result = validate_lines(grid)

    # Assert
    assert result["status"] == "incomplete"
    assert result["failed_lines"] == []
