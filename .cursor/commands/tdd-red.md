# TDD RED — `validate_lines`

**대상:** Control `validate_lines(grid) -> ValidateLinesResult`  
**범위:** `tests/`만 수정. 이번 Phase는 RED만 수행한다.

---

## Phase 선언 (필수)

응답 **첫 줄**에 반드시 적는다:

```
[RED] validate_lines — <한 줄 목표>
```

예: `[RED] validate_lines — 대각-only FAIL(D1) 격자에서 status=fail, failed_lines=["D1"]`

---

## RED 절차 (AAA)

각 테스트는 **Arrange → Act → Assert** 순서로 작성한다.

| 단계 | 내용 |
|------|------|
| **Arrange** | 4×4 `grid` 준비. 빈 칸=0, 값 1~16. 테스트 의도를 함수명·docstring에 명시 |
| **Act** | `result = validate_lines(grid)` 한 번만 호출 |
| **Assert** | `result["status"]`, `result["failed_lines"]`를 **구체적으로** 검증 |

RED 성공 기준: `pytest`가 **실패**한다 (구현 미완 또는 `...` 스텁).  
통과하면 RED가 아니다 — assert를 더 엄격히 하거나 아직 구현된 동작을 검증하지 않았는지 확인.

---

## pytest 예시

### 1) 대각-only FAIL (Mom Test 핵심)

```python
def test_diagonal_only_fail_reports_d1():
    # Arrange: 행·열은 34, D1(↘)만 불일치
    grid = [
        [16, 3, 2, 13],
        [5, 10, 11, 8],
        [9, 6, 7, 12],
        [4, 15, 14, 1],
    ]

    # Act
    result = validate_lines(grid)

    # Assert
    assert result["status"] == "fail"
    assert result["failed_lines"] == ["D1"]
```

### 2) 합 ≠ 34 (행 위반)

```python
def test_row_sum_not_34_reports_failed_row():
    grid = [
        [16, 3, 2, 12],  # R1 sum = 33
        [5, 10, 11, 8],
        [9, 6, 7, 12],
        [4, 15, 14, 1],
    ]

    result = validate_lines(grid)

    assert result["status"] == "fail"
    assert "R1" in result["failed_lines"]
```

### 3) incomplete (빈 칸 존재)

```python
def test_partial_grid_with_blanks_is_incomplete():
    grid = [
        [16, 3, 2, 13],
        [5, 10, 11, 0],
        [9, 6, 0, 12],
        [4, 15, 14, 1],
    ]

    result = validate_lines(grid)

    assert result["status"] == "incomplete"
    assert result["failed_lines"] == []
```

### 실행

```bash
python -m pytest tests/test_validate_lines.py -v
```

기대: **FAILED** (RED). 통과 시 RED 미달.

---

## 보고 형식

RED 작업 후 아래 형식으로 보고한다.

```markdown
[RED] validate_lines — <한 줄 목표>

## 추가한 테스트
- `test_<name>`: <검증하는 Rule/실패 조건 한 줄>

## Arrange 요약
- 격자 특성: (예: 행·열 OK, D1만 틀림 / 빈 칸 2개)

## Assert
- `status`: `<pass|fail|incomplete>` 기대
- `failed_lines`: `[...]` 기대

## pytest 결과
- 명령: `python -m pytest tests/test_validate_lines.py::<test> -v`
- 결과: FAILED — <실패 메시지 한 줄>

## 다음 (GREEN 힌트만, 구현 금지)
- `src/validate_lines.py`에서 <최소로 필요한 동작> 구현 필요
```

---

## 금지 (RED 위반)

| 금지 | 이유 |
|------|------|
| `src/` **어떤 파일도** 수정 | GREEN Phase 전용 |
| assert 완화 (`==` → `in`, 기대값 축소) | RED 회피 |
| `@pytest.mark.skip`, `xfail`, 테스트 삭제 | RED 회피 |
| GREEN/REFACTOR 구현·리팩터 | Phase 혼합 금지 |
| Boundary·Solver·GUI 추가 | 세션 3 범위 외 |

---

## `failed_lines` ID (SSOT)

`"R1"`~`"R4"`, `"C1"`~`"C4"`, `"D1"`, `"D2"` 만 사용.

## 참고

- API: `.cursorrules` — `ValidateLinesResult`
- 실패 조건 ≥3: 합≠34, 범위/중복, 빈 칸≠2, 대각-only FAIL 등을 테스트 이름으로 고정
