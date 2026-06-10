# Golden Master — Approval Test 구축·검증

**역할:** GREEN **PASS** 직후, 대상 Test ID에 **Golden Master(Approval Test)** 를 연결·생성·검증한다.  
**범위:** `tests/_approval.py`, `tests/golden/`, 승인용 테스트 훅만. `src/` 로직 변경은 **회귀 수정** 때만.  
**전제:** 대상 Test ID의 단위 `pytest`가 이미 **PASS**.

> **Track A (Boundary):** Layer만 `boundary`로 바꾸면 동일 절차·포맷 규칙을 재사용한다. UI Track에서만 `errors=E001`~`E005` 사용.

---

## Phase 선언 (필수)

응답 **첫 줄**에 반드시 적는다:

```
Phase: green | Layer: entity | Track: Logic
```

**한 줄 목표** (선언 다음 줄):

```
— Golden Master: T-LOG-NNN · <test 함수명> approval 연결
```

---

## 전제 조건 (진입 게이트)

| # | 조건 | 확인 명령 |
|---|------|-----------|
| 1 | 대상 Test ID **pytest PASS** | `python -m pytest tests/<file>.py::<test> -v` |
| 2 | `/green-minimal` 또는 동등 GREEN 완료 | 채팅·Report·플랜 참조 |
| 3 | golden **수동 편집으로 통과 우회** 안 함 | 아래「금지」참조 |

**PASS 아니면:** golden 작업 **중단** → `/green-minimal` 먼저.

---

## Golden 파일 포맷 (SSOT, 고정)

승인 스냅샷은 **한 줄** 문자열. 필드 순서·구분자 변경 금지.

```
status=<int> lines[1]=<int> lines[2]=<int> lines[3]=<int> lines[4]=<int> lines[5]=<int> lines[6]=<int> errors=<CODE>
```

| 필드 | 규칙 |
|------|------|
| **status** | `0`=pass, `1`=fail, `2`=incomplete |
| **lines[1]~lines[6]** | **1-index** 실패 플래그 (`0`=해당 슬롯 OK, `1`=FAIL). 슬롯 SSOT: `1=R1, 2=R2, 3=R3, 4=R4, 5=C1, 6=C2` |
| **errors** | 고정 문자열. Logic Track: **`NONE`만** 허용. UI Track: `E001`~`E005` 중 하나 또는 `NONE` |

**대각(D1/D2) 전용 FAIL:** `lines[1]~[6]`는 모두 `0`, `status=1`. `failed_lines`의 `D1`/`D2`는 별도 필드로 직렬화:

```
status=<int> lines[1]=<int> … lines[6]=<int> diag=<NONE|D1|D2|D1,D2> errors=<CODE>
```

- `diag` 없으면 `NONE`. 순서: `D1`, `D2` 알파벳순.
- **직렬화·역직렬화는 `tests/_approval.py` 한 곳**에서만 수행.

### 예시 (MagicSquare_XX)

| 케이스 | golden 한 줄 |
|--------|----------------|
| T-LOG-001 D1 fail | `status=1 lines[1]=0 lines[2]=0 lines[3]=0 lines[4]=0 lines[5]=0 lines[6]=0 diag=D1 errors=NONE` |
| T-LOG-002 R1 fail | `status=1 lines[1]=1 lines[2]=0 lines[3]=0 lines[4]=0 lines[5]=0 lines[6]=0 diag=NONE errors=NONE` |
| T-LOG-003 incomplete | `status=2 lines[1]=0 lines[2]=0 lines[3]=0 lines[4]=0 lines[5]=0 lines[6]=0 diag=NONE errors=NONE` |

---

## 절차 (순서 고정)

| # | 단계 | 작업 |
|---|------|------|
| **1** | **`assert_matches_golden` 확보** | `tests/_approval.py`에 없으면 생성 (아래 API SSOT) |
| **2** | **golden 경로 연결** | `tests/golden/{id}.approved.txt` — `{id}` = Test ID (`T-LOG-001` 등, 소문자·하이픈 유지) |
| **3** | **기준 파일 생성** | `UPDATE_GOLDEN=1` 로 `pytest` 실행 → golden **자동** 기록 |
| **4** | **matched 확인** | `UPDATE_GOLDEN` **없이** 동일 `pytest` → `matched` |

### 1) `tests/_approval.py` API (SSOT)

없으면 생성한다. 외부에서 golden 포맷을 파싱하지 않는다.

```python
import os
from pathlib import Path

GOLDEN_DIR = Path(__file__).parent / "golden"


def serialize_snapshot(status: int, lines: list[int], diag: str = "NONE", errors: str = "NONE") -> str:
    """int[6] 1-index lines[1]..lines[6]; errors fixed CODE string."""
    if len(lines) != 6:
        raise ValueError("lines must be int[6] (1-index slots R1..C2)")
    parts = [f"status={status}"]
    for i, v in enumerate(lines, start=1):
        parts.append(f"lines[{i}]={v}")
    parts.append(f"diag={diag}")
    parts.append(f"errors={errors}")
    return " ".join(parts)


def assert_matches_golden(actual: str, golden_id: str) -> None:
    """Compare actual snapshot to tests/golden/{golden_id}.approved.txt."""
    path = GOLDEN_DIR / f"{golden_id}.approved.txt"
    if os.environ.get("UPDATE_GOLDEN") == "1":
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(actual.strip() + "\n", encoding="utf-8")
        return
    expected = path.read_text(encoding="utf-8").strip()
    assert actual.strip() == expected, f"golden mismatch: {golden_id}\nexpected: {expected}\nactual:   {actual.strip()}"
```

테스트에서 `validate_lines` 결과 → `serialize_snapshot(...)` → `assert_matches_golden(..., "T-LOG-001")`.

### 2) golden 경로 규칙

| 항목 | 값 |
|------|-----|
| **디렉터리** | `tests/golden/` |
| **파일명** | `{Test ID}.approved.txt` (예: `tests/golden/T-LOG-001.approved.txt`) |
| **내용** | 포맷 SSOT **한 줄** (+ trailing newline) |

### 3) 기준 파일 생성 (`UPDATE_GOLDEN=1`)

```bash
# Windows PowerShell
$env:UPDATE_GOLDEN=1; python -m pytest tests/test_validate_lines.py::test_diagonal_only_fail_reports_d1 -v

# Unix / Git Bash
UPDATE_GOLDEN=1 python -m pytest tests/test_validate_lines.py::test_diagonal_only_fail_reports_d1 -v
```

- 구현·테스트가 PASS 상태에서만 실행.
- golden은 **런타임 직렬화 결과**로만 생성 — 손으로 쓰지 않음.

### 4) matched 확인 (`UPDATE_GOLDEN` 없음)

```bash
python -m pytest tests/test_validate_lines.py::test_diagonal_only_fail_reports_d1 -v
```

- 기대: **PASSED** (`assert_matches_golden` matched).
- 불일치 시: `src/` 회귀 수정 후 **3→4 재실행**. golden 수동 수정 **금지**.

---

## 승인 테스트 연결 패턴

대상 단위 테스트 끝에 approval 훅 추가 (또는 `test_*_golden` 형제 테스트):

```python
from _approval import assert_matches_golden, serialize_snapshot

def test_diagonal_only_fail_reports_d1_golden():
  result = validate_lines(grid)
  # … Arrange grid 동일 …
  lines = [0, 0, 0, 0, 0, 0]  # int[6] 1-index slots
  snap = serialize_snapshot(1, lines, diag="D1", errors="NONE")
  assert_matches_golden(snap, "T-LOG-001")
```

- `{id}` = 플랜 Test ID와 **동일 문자열**.

---

## 금지

| 금지 | 이유 |
|------|------|
| **golden 파일 수동 편집**으로 matched 통과 | Approval Test 무력화 |
| PASS 전 golden 생성 | 기준 오염 |
| 포맷 필드 순서·`int[6]` 길이 변경 | diff 불가·SSOT 파괴 |
| Logic Track에서 `errors` ≠ `NONE` | E001~E005는 UI 전용 |
| `UPDATE_GOLDEN=1` 없이 golden 덮어쓰기 | 의도치 않은 기준 변경 |
| assert 완화·golden 삭제로 실패 숨김 | 회귀 누락 |
| **git commit / push** (사용자 미요청 시) | `.cursorrules` |

---

## 보고 형식 (필수)

```markdown
Phase: green | Layer: entity | Track: Logic
— Golden Master: T-LOG-NNN · <test 함수명> approval 연결

## 대상 Test ID
- `T-LOG-NNN` → `test_<name>`: PASS (전제 확인됨)

## Golden
| 항목 | 값 |
|------|-----|
| **경로** | `tests/golden/T-LOG-NNN.approved.txt` |
| **matched** | Yes / No |
| **diff 요약** | 없음 / `status` … / `lines[3]` expected 0 actual 1 … |

## 실행
| 단계 | 명령 | 결과 |
|------|------|------|
| 생성 | `UPDATE_GOLDEN=1 pytest …::test_<name> -v` | golden written |
| 검증 | `pytest …::test_<name> -v` | PASSED (matched) |

## 변경 파일
- `tests/_approval.py` (생성/수정)
- `tests/golden/T-LOG-NNN.approved.txt` (자동 생성)
- `tests/test_*.py` (approval 훅 연결)

## 다음
- 다음 PASS Test ID golden · `/refactor-smell` (전체 PASS 후) · `/export-session`
```

**diff 요약:** mismatch 시 `expected` vs `actual` 한 줄 차이만 요약. 수동 golden patch 제안 **금지** — `src/` 또는 직렬화 로직 수정.

---

## pytest 명령 예시

### 기준 생성 (UPDATE_GOLDEN)

```bash
$env:UPDATE_GOLDEN=1; python -m pytest tests/test_validate_lines.py::test_diagonal_only_fail_reports_d1_golden -v
```

### matched 검증

```bash
python -m pytest tests/test_validate_lines.py::test_diagonal_only_fail_reports_d1_golden -v
```

### golden 디렉터리 전체 (선택)

```bash
python -m pytest tests/ -k golden -v
```

---

## 자동 추출 (입력 없이 동작)

`/golden-master` 만 호출 시:

| 우선순위 | 소스 | 추출 |
|----------|------|------|
| 1 | 채팅·GREEN 보고 | 가장 최근 PASS Test ID |
| 2 | `tests/` | PASS이나 golden 미연결 테스트 |
| 3 | `/red-test-plan` 블록 2 | Test ID ↔ 함수명 |

---

## 참고 (SSOT)

| 문서 | 용도 |
|------|------|
| `.cursor/commands/green-minimal.md` | GREEN PASS 전제 |
| `.cursor/commands/red-test-plan.md` | Test ID·플랜 |
| `src/constants.py` | `LINE_IDS` ↔ `lines[1]~[6]` 슬롯 |
| `.cursorrules` | API·ECB |
| `.cursor/commands/refactor-smell.md` | Reflect 다음 단계 |
| `.cursor/commands/export-session.md` | 세션 export |

---

## 트리거

```
/golden-master
```

대상 Test ID 1건에 대해 절차 1~4를 수행하고 보고 형식으로 결과를 출력한다.
