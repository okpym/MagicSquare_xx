# GREEN Minimal — ARRR R단계 (Respond = GREEN)

**역할:** RED **1묶음**당 `src/` **최소 구현**만 추가한다. **1커밋 = 1 RED 묶음** 원칙.  
**범위:** 이번 묶음의 Test ID만 GREEN. 나머지 RED는 **의도적으로** 남긴다.  
**다음 단계:** 다음 RED 묶음 → `/green-minimal` 반복 → PASS 후 `/golden-master` → 전체 PASS 후 `/refactor-smell`.

> **Track A (Boundary):** Layer만 `boundary`로 바꾸면 동일 절차·금지 규칙을 재사용한다.

---

## Phase 선언 (필수)

응답 **첫 줄**에 반드시 적는다:

```
Phase: green | Layer: entity | Track: Logic
```

| 필드 | 값 | 비고 |
|------|-----|------|
| **Phase** | `green` | REFACTOR 금지 |
| **Layer** | `entity` \| `boundary` | 세션 3 Control(`validate_lines`) → `entity` |
| **Track** | `Logic` \| `UI` | Logic=판정·도메인. UI=Boundary 표시 |

**한 줄 목표** (선언 다음 줄):

```
— T-LOG-NNN GREEN: <이번 묶음에서 PASS시킬 Test ID·Rule 한 줄>
```

---

## RED 묶음 SSOT (자동 추출)

`/green-minimal` 호출 시 **추가 입력 없이** 아래에서 **이번 1묶음** Test ID를 확정한다.

| 우선순위 | 소스 | 추출 |
|----------|------|------|
| 1 | 채팅·`/red-test-plan` 출력 | 블록 3「RED 묶음 범위」 |
| 2 | `tests/` | 아직 FAILED인 **가장 앞** Test ID 1묶음 |
| 3 | `Report/`·`.cursorrules` | Rule·API·`failed_lines` ID |

**1묶음 = Test ID 1~N개** (플랜에서 한 사이클로 묶인 집합). 한 번의 GREEN에서 **한 묶음만** 처리한다.

---

## GREEN 절차 (순서 고정)

| # | 단계 | 내용 |
|---|------|------|
| **1** | **RED 재확인** | 대상 Test ID의 Given/When/Then·기대 assert를 읽고, 현재 `pytest`가 **FAILED**인지 확인 |
| **2** | **`src/` 최소 구현** | 이번 묶음을 PASS시키는 **최소** 코드만 추가·수정. 다른 Test ID를 통과시키려는 선행 구현 금지 |
| **3** | **`pytest.fail` 제거·assert 교체** | 스켈레톤의 `pytest.fail("RED")`·플레이스홀더 assert를 **플랜의 Then**으로 교체 (이미 assert가 있으면 `src/`만 수정) |
| **4** | **PASS 확인** | 단일 테스트 PASS → 파일 전체 `pytest` 실행 → **회귀 FAILED 즉시 수정** |

### 1) RED 재확인

```bash
python -m pytest tests/test_validate_lines.py::test_diagonal_only_fail_reports_d1 -v
```

- 기대: **FAILED** (아직 GREEN 전).
- 이미 PASS면: 이번 묶음이 아님 — 플랜·Test ID 재확인.

### 2) 최소 구현 원칙

- **하드코딩·매직넘버 금지** — `34` 등은 `src/constants.py`의 `MAGIC_CONSTANT`만 참조.
- `failed_lines` ID는 `constants.LINE_IDS` SSOT와 일치.
- **이번 묶음 Rule만** 구현 (예: T-LOG-001 → D1 판정만; R1·incomplete 동시 해결 금지).

### 3) 테스트 쪽 변경

- GREEN에서 `tests/` 수정은 **허용**: `pytest.fail` 제거, 스텁 assert → 실제 Then.
- **assert 완화 금지** (`==` → `in`, 기대값 축소, `failed_lines` 생략).

### 4) PASS 확인

```bash
# 단일 (이번 묶음)
python -m pytest tests/test_validate_lines.py::test_diagonal_only_fail_reports_d1 -v

# 파일 전체 (회귀)
python -m pytest tests/test_validate_lines.py -v
```

- **이번 묶음 Test ID:** PASS 필수.
- **다른 Test ID:** FAILED 허용 (아직 RED). 단, **이전에 PASS였던 테스트가 FAIL**이면 회귀 — 즉시 수정.

---

## ECB·상수 규칙

| 계층 | import 허용 | 금지 |
|------|-------------|------|
| **Entity** (`constants.py`, `magic_square.py`) | 표준 라이브러리, 계층 내부 | `boundary`·`control` 모듈 import |
| **Control** (`validate_lines.py`) | Entity (`constants` 등) | Boundary import; Entity에 판정 로직 역류 |
| **Boundary** | Control 호출만 | 판정 로직 중복 |

| 항목 | 규칙 |
|------|------|
| **매직 넘버** | `MAGIC_CONSTANT`, `LINE_IDS` → `src/constants.py` SSOT |
| **E001~E005** | `raise`·`return`·dict 키로 **emit 금지** (Logic Track GREEN) |
| **에러 처리** | `validate_lines`는 `{"status", "failed_lines"}` 계약만; 예외 코드 체계 도입 금지 |

---

## 금지 (GREEN 위반)

| 금지 | 이유 |
|------|------|
| **이번 RED 묶음 외** Test ID 동시 해결 | 1묶음=1최소구현; TDD 사이클 분리 |
| **REFACTOR** (중복 제거·이름 정리·구조 개편) | 별도 Phase |
| **assert 완화** | GREEN 회피 |
| `@pytest.mark.skip`, `xfail`, 테스트 삭제 | RED/GREEN 회피 |
| 하드코딩 `34`·임의 line ID 문자열 산재 | `constants.py` SSOT 위반 |
| E001~E005 raise/return | Boundary 관심사; Logic GREEN 범위 외 |
| Entity → boundary/control import | ECB 역방향 의존 |
| **git commit / push** (사용자 미요청 시) | `.cursorrules` |

---

## git (사용자 요청 시만)

- **1커밋 = 1 RED 묶음** (이번 PASS한 Test ID 묶음만 스테이징).
- 사용자가 "커밋해줘"라고 명시할 때만 실행.
- 메시지 예: `green: T-LOG-001 diagonal-only D1 fail`

---

## 보고 형식 (필수)

```markdown
Phase: green | Layer: entity | Track: Logic
— T-LOG-NNN GREEN: <한 줄 목표>

## PASS Test ID
- `T-LOG-NNN` → `test_<name>`: PASSED

## 변경 파일
| 파일 | 변경 요약 |
|------|-----------|
| `src/validate_lines.py` | … |
| `tests/test_validate_lines.py` | `pytest.fail` 제거 (해당 시) |

## pytest 결과
| 명령 | 결과 |
|------|------|
| `python -m pytest tests/test_validate_lines.py::test_<name> -v` | PASSED |
| `python -m pytest tests/test_validate_lines.py -v` | N passed, M failed (회귀 0) |

## 회귀
- 없음 / <FAILED 테스트명> → <수정 내용 한 줄>

## 남은 RED (의도적)
- `T-LOG-00X`: …

## 다음
- `/green-minimal` (다음 묶음) · `/golden-master` (PASS 직후) · `/export-session`
```

**회귀 실패 시:** 보고 전에 **반드시** 원인 수정 후 재실행. "나중에 고침" 금지.

---

## pytest 명령 예시

### 단일 테스트 (이번 묶음)

```bash
python -m pytest tests/test_validate_lines.py::test_diagonal_only_fail_reports_d1 -v
```

### 파일 전체 (회귀·남은 RED 확인)

```bash
python -m pytest tests/test_validate_lines.py -v
```

---

## MagicSquare_XX 기본 묶음 (참고)

| 묶음 | Test ID | 테스트 함수 | 최소 구현 초점 |
|------|---------|-------------|----------------|
| 1 | T-LOG-001 | `test_diagonal_only_fail_reports_d1` | D1(↘) 합 판정 → `fail`, `["D1"]` |
| 2 | T-LOG-002 | `test_row_sum_not_34_reports_failed_row` | 행 합 ≠ `MAGIC_CONSTANT` → `fail`, `R*` |
| 3 | T-LOG-003 | `test_partial_grid_with_blanks_is_incomplete` | `0` 포함 → `incomplete`, `[]` |

플랜이 다르면 **플랜 SSOT**가 우선.

---

## 참고 (SSOT)

| 문서 | 용도 |
|------|------|
| `.cursorrules` | API·ECB·TDD·`failed_lines` |
| `src/constants.py` | `MAGIC_CONSTANT`, `LINE_IDS` |
| `.cursor/commands/red-test-plan.md` | RED 묶음·Test ID·플랜 |
| `.cursor/commands/golden-master.md` | PASS 후 approval |
| `.cursor/commands/export-session.md` | 세션 export |
| `.cursor/commands/tdd-red.md` | RED assert·AAA |

---

## 트리거

```
/green-minimal
```

추가 인자 없이 **다음 RED 묶음 1개**만 GREEN하고 보고 형식으로 결과를 출력한다.
