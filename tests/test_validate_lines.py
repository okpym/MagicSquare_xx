from validate_lines import validate_lines


def test_diagonal_only_fail_reports_d1():
    """Test ID: T-LOG-001 — 행·열·D2=34, D1(↘)≠34; Mom Test 대각 누락 패턴."""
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
    """Test ID: T-LOG-002 — R1 합≠34 → fail, 깨진 행 ID 포함."""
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
    """Test ID: T-LOG-003 — 빈 칸 2개 슬라이드 격자 → incomplete, failed_lines=[]."""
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


def test_value_out_of_range_reports_fail():
    """Test ID: T-LOG-004 — 완전 채움, 1~16 밖 값 1칸 → fail."""
    # Arrange
    grid = [
        [1, 2, 3, 4],
        [5, 6, 7, 8],
        [9, 10, 11, 12],
        [13, 14, 15, 17],  # 17 is out of range; 16 missing
    ]

    # Act
    result = validate_lines(grid)

    # Assert
    assert result["status"] == "fail"


def test_duplicate_value_reports_fail():
    """Test ID: T-LOG-005 — 완전 채움, 1~16 중복 1쌍 (대각-only synthetic과 분리) → fail."""
    # Arrange
    grid = [
        [1, 2, 3, 4],
        [5, 6, 7, 8],
        [9, 10, 11, 12],
        [13, 14, 1, 16],  # duplicate 1; 15 missing
    ]

    # Act
    result = validate_lines(grid)

    # Assert
    assert result["status"] == "fail"


def test_blank_count_not_two_reports_fail():
    """Test ID: T-LOG-006 — 빈 칸 수≠2 (3개) → fail."""
    # Arrange
    grid = [
        [0, 3, 2, 13],
        [5, 10, 11, 0],
        [9, 6, 0, 12],
        [4, 15, 14, 1],
    ]

    # Act
    result = validate_lines(grid)

    # Assert
    assert result["status"] == "fail"
