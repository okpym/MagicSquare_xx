# RED Skeleton — ARRR A단계 (Ask = RED ④)

**역할:** `/red-test-plan` 플랜대로 `tests/`에 **RED 스켈레톤·실패 assert**만 작성한다.  
**범위:** `tests/`만 생성·수정. `src/` 변경 **금지**.  
**전제:** `/red-test-plan` 4블록이 채팅·Report에 존재 (없으면 먼저 자동 실행).

> **Track A (Boundary):** Layer만 `boundary`로 바꾸면 동일 절차·금지 규칙을 재사용한다.

---

## Phase 선언 (필수)

응답 **첫 줄**:

```
Phase: red | Layer: entity | Track: Logic
```

**한 줄 목표:**

```
— RED Skeleton: <RED 묶음 Test ID> · <파일 경로>
```

---

## 입력 없이 동작

`/red-skeleton` 만 호출해도 동작한다. **추가 인자·질문 없이** SSOT에서 이번 RED 묶음을 확정한다.

| 우선순위 | 소스 | 추출 |
|----------|------|------|
| 1 | 채팅·`/red-test-plan` 블록 3 | 파일 경로·함수명·RED 묶음 범위 |
| 2 | `docs/PRD.md` | FR → Test ID |
| 3 | `.cursorrules` | API·격자·`failed_lines` ID |
| 4 | `tests/` | 미작성 Test ID 중 **앞** 묶음 1개 |

---

## 절차 (순서 고정)

| # | 단계 | 내용 |
|---|------|------|
| **1** | **플랜 재확인** | 블록 2 Track 표·블록 3 테스트 플랜 읽기 |
| **2** | **테스트 파일 작성** | AAA 스켈레톤 + **실패하는** assert (또는 `pytest.fail("RED: T-LOG-NNN")` 후 assert로 교체 가능) |
| **3** | **Test ID 주석** | 각 함수 docstring에 `Test ID: T-LOG-NNN` 명시 |
| **4** | **RED 확인** | `pytest` → 대상 테스트 **FAILED** (통과 시 RED 미달) |

---

## 스켈레톤 패턴 (AAA)

```python
"""Test ID: T-LOG-001 — diagonal-only FAIL, D1."""
import pytest
from validate_lines import validate_lines


def test_diagonal_only_fail_reports_d1():
    # Arrange
    grid = [
        [1, 1, 16, 16],
        [2, 15, 1, 16],
        [16, 2, 15, 1],
        [15, 16, 2, 1],
    ]

    # Act
    result = validate_lines(grid)

    # Assert — RED: 구현 전 반드시 실패
    assert result["status"] == "fail"
    assert result["failed_lines"] == ["D1"]
```

- 스텁만 있고 assert가 없으면 `pytest.fail("RED: T-LOG-001")`로 **명시적 RED** 가능.
- `tdd-red.md` 예시 격자·assert와 **플랜 Then**이 충돌하면 **플랜 SSOT** 우선.

---

## pytest 명령

```bash
# 이번 묶음
python -m pytest tests/test_validate_lines.py::test_diagonal_only_fail_reports_d1 -v

# 파일 전체 (다른 RED FAILED 허용)
python -m pytest tests/test_validate_lines.py -v
```

**RED 성공:** 대상 테스트 **FAILED**. 전체 통과면 assert 강화 또는 `src/` 오염 여부 확인.

---

## 보고 형식

```markdown
Phase: red | Layer: entity | Track: Logic
— RED Skeleton: T-LOG-001 ~ T-LOG-003 · tests/test_validate_lines.py

## 작성한 테스트
| Test ID | 함수명 | Then 요약 |
|---------|--------|-----------|
| T-LOG-001 | `test_diagonal_only_fail_reports_d1` | fail, ["D1"] |

## pytest 결과
| 명령 | 결과 |
|------|------|
| `pytest …::test_<name> -v` | FAILED — <한 줄> |

## 다음 (구현 힌트만)
- `/green-minimal` — T-LOG-001 묶음부터

---
/green-minimal 으로 넘길 준비됐다.
```

**완료 한 줄 (필수):**

```
/green-minimal 으로 넘길 준비됐다.
```

---

## 금지

| 금지 | 이유 |
|------|------|
| `src/` 수정·생성 | GREEN 전용 |
| GREEN / REFACTOR 구현 | Phase 혼합 |
| assert 완화·skip·xfail·테스트 삭제 | RED 회피 |
| 플랜 외 Test ID 동시 추가 | 1묶음 원칙 |
| Domain Mock (Logic) | `red-test-plan` 블록 4 |
| E001~E005 emit 기대 | Logic Track 금지 |
| **git commit / push** (사용자 미요청 시) | `.cursorrules` |

---

## 참고 (SSOT)

| 문서 | 용도 |
|------|------|
| `.cursor/commands/red-test-plan.md` | C2C·플랜·묶음 |
| `.cursor/commands/tdd-red.md` | AAA·격자 예시 |
| `docs/PRD.md` | FR (없으면 Report 03·04) |
| `.cursorrules` | API·TDD |

---

## 트리거

```
/red-skeleton
```

플랜의 **RED 묶음 1회분** 스켈레톤을 작성하고 pytest FAILED를 확인한 뒤 보고한다.
