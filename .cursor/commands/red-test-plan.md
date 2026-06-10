# RED Test Plan — ARRR A단계 (Ask = RED ③)

**역할:** C2C 설계표·테스트 플랜 **문서만** 작성한다. 코드·테스트 파일은 **생성하지 않는다**.  
**범위:** 채팅·PRD·`.cursorrules`·`Report/`에서 SSOT를 읽고 **4블록 표**를 출력한다.  
**다음 단계:** `/red-skeleton` — 실제 `tests/` 스켈레톤·RED assert 작성.

### ARRR 파이프라인 (MagicSquare_xx)

| 단계 | Command | 산출 |
|------|---------|------|
| **Ask** | `/red-test-plan` | C2C 4블록 (본 Command) |
| **Ask** | `/red-skeleton` | RED pytest FAILED |
| **Respond** | `/green-minimal` | 묶음별 PASS |
| **Respond** | `/golden-master` | golden matched |
| **Reflect** | `/refactor-smell` → `/refactor-safe` | Smell 표 → 안전 리팩터 |
| **Export** | `/export-session` | Report + Transcript + Checklist |

> **Track A (Boundary):** 본 Command는 **Track B (Logic)** 기본값으로 작성되어 있다. Boundary(UI) 세션이면 **Layer만 `boundary`로 바꾸고** 동일 4블록·금지 규칙을 그대로 재사용한다.

---

## Phase 선언 (필수)

응답 **첫 줄**에 반드시 적는다 (`[RED]` 대신 파이프 형식):

```
Phase: red | Layer: entity | Track: Logic
```

| 필드 | 값 | 비고 |
|------|-----|------|
| **Phase** | `red` | GREEN·REFACTOR 금지 |
| **Layer** | `entity` \| `boundary` | ECB 계층. 세션 3 Control(`validate_lines`) → `entity` |
| **Track** | `Logic` \| `UI` | Logic=도메인·판정. UI=Boundary 표시·입출력 |

**한 줄 목표** (선언 다음 줄):

```
— <세션 주제 한 줄, PRD·채팅에서 자동 추출>
```

---

## 입력 없이 동작 (자동 추출)

`/red-test-plan` 만 호출해도 동작한다. **추가 인자·질문 없이** 아래 순서로 SSOT를 읽는다.

| 우선순위 | 소스 | 추출 항목 |
|----------|------|-----------|
| 1 | `docs/PRD.md` | FR-* 요구사항, 세션 주제, Acceptance Criteria |
| 2 | `.cursorrules` | 도메인·API·ECB·TDD·`failed_lines` ID |
| 3 | `Report/` 최신 문서 | Mom Test 증거, 성공 기준, Open Questions |
| 4 | 현재 채팅 | 이미 확정된 대상 함수·격자·실패 조건 |

### Test ID 명명 (자동 부여)

| 패턴 | 예시 | 용도 |
|------|------|------|
| `T-LOG-NNN` | `T-LOG-001` | Track Logic, Layer entity |
| `T-UI-NNN` | `T-UI-001` | Track UI, Layer boundary |

- NNN은 **001부터** FR·Rule 순서대로 증가.
- 이미 채팅·PRD에 Test ID가 있으면 **그 ID를 SSOT**로 유지.
- 실패 조건 ≥3 (`.cursorrules`): 합≠34, 범위/중복, 빈 칸≠2, **대각-only FAIL** 등을 각각 **별도 Test ID**로 고정.

### PRD 없을 때

`docs/PRD.md`가 없으면 `.cursorrules` + `Report/03`·`04` 성공 기준을 FR 대용으로 인용하고, Open Questions에 "PRD 미작성"을 명시한다.

---

## 출력 4블록 (표 형식, 필수)

아래 **4개 섹션을 순서대로** 출력한다. 각 블록은 **마크다운 표**로 작성한다.

---

### 블록 1 — C2C (Rule1~3)

PRD **FR 인용** → **To-Do 1개** → **Test ID + Given/When/Then**.

| Rule | PRD FR (인용) | To-Do (1개) | Test ID | Given | When | Then |
|------|---------------|-------------|---------|-------|------|------|
| **Rule1** | FR-…: … | … | T-LOG-001 | … | … | … |
| **Rule2** | FR-…: … | … | T-LOG-002 | … | … | … |
| **Rule3** | FR-…: … | … | T-LOG-003 | … | … | … |

**C2C 규칙**

- Rule1~3은 **서로 다른 실패 조건**을 커버 (Mom Test·세션 성공 기준과 연결).
- **Given:** 4×4 `grid` 특성 (빈 칸=0, 값 1~16, synthetic 격자 요약).
- **When:** 대상 함수 1회 호출 (예: `validate_lines(grid)`).
- **Then:** `status`, `failed_lines` 등 **구체적** 기대값 (`"R1"`~`"R4"`, `"C1"`~`"C4"`, `"D1"`, `"D2"` 만).

**MagicSquare_XX 기본 매핑 (SSOT, PRD 없을 때 FR 대용)**

| Rule | FR 대용 (`.cursorrules` / Report 03) | 대표 Test ID |
|------|--------------------------------------|--------------|
| Rule1 | 10선 합=34, **대각-only FAIL** 재현 (Mom Test) | T-LOG-001 |
| Rule2 | 행/열 합 ≠ 34 → `fail` + `failed_lines` | T-LOG-002 |
| Rule3 | 빈 칸(0) 존재 → `incomplete`, `failed_lines=[]` | T-LOG-003 |

---

### 블록 2 — Track B 표 (Logic)

| Test ID | 대상 함수 | Given → Then | Invariant | Expected RED Failure |
|---------|-----------|--------------|-----------|----------------------|
| T-LOG-001 | `validate_lines` | 행·열·D2=34, D1≠34 격자 → `status=fail`, `failed_lines=["D1"]` | 10선 ID SSOT; Control만 판정 | `AssertionError` 또는 스텁 `None`/미구현 |
| T-LOG-002 | `validate_lines` | R1 합≠34 → `fail`, `"R1" in failed_lines` | 합 상수 34는 Entity SSOT | 동상 |
| T-LOG-003 | `validate_lines` | 빈 칸 2개 슬라이드 격자 → `incomplete`, `[]` | 0=빈 칸; 완전 채움 전 보류 | 동상 |

- **Invariant:** 테스트가 깨지면 안 되는 도메인·API 불변식 (매직 넘버 위치, ID 집합 등).
- **Expected RED Failure:** `/red-skeleton` 직후 `pytest`에서 **기대하는 실패 유형** (assert 미달 vs `TypeError` 등).

> Layer=`boundary`, Track=`UI`일 때는 표 제목을 **「Track A 표 (UI)」**로 바꾸고, 대상 함수·Then을 Boundary 계약(표시 문자열·이벤트)으로 채운다.

---

### 블록 3 — 테스트 플랜

| 항목 | 값 |
|------|-----|
| **파일 경로** | `tests/test_validate_lines.py` (Logic) / `tests/test_<boundary>.py` (UI) |
| **함수명** | `test_diagonal_only_fail_reports_d1`, `test_row_sum_not_34_reports_failed_row`, `test_partial_grid_with_blanks_is_incomplete`, … |
| **conftest 픽스처** | 없음 (세션 4 기준) — 필요 시 `tests/conftest.py`에 `sample_grid_pass`, `sample_grid_d1_fail` 등 **이름만** 기재 |
| **pytest 명령** | `python -m pytest tests/test_validate_lines.py -v` |
| **RED 묶음 범위** | T-LOG-001 ~ T-LOG-003 (동일 파일·동일 Phase RED 사이클 1회분) |

**플랜 규칙**

- AAA (Arrange → Act → Assert) 순서를 함수명·docstring에 반영할 것을 명시.
- import: `from validate_lines import validate_lines` (`pyproject.toml` `pythonpath=src`).
- **파일을 만들지 않는다** — 경로·이름·명령만 기재.

---

### 블록 4 — ECB·Mock 점검

| 점검 항목 | Logic Track (기본) | UI Track (boundary) |
|-----------|-------------------|---------------------|
| **ECB 계층** | Control `validate_lines`만 판정; Entity는 데이터·상수만 | Boundary는 표시만; **판정 로직 중복 금지** |
| **Domain Mock** | **금지** — 실제 `grid`·도메인 타입 사용 | Control은 **실제 호출** 또는 계약 스텁 1곳만 |
| **E001~E005 emit** | **금지** — 에러 코드·Boundary 이벤트를 테스트에서 emit/기대하지 않음 | UI 전용 Command에서만 정의; Logic RED에 혼입 금지 |
| **Solver·GUI** | 세션 3 범위 외 | Boundary 미구현 시 플랜에 "범위 외" 명시 |
| **매직 넘버 34** | `src/constants.py` SSOT만 참조 (테스트에 34 하드코딩 지양) | — |

**Logic Track 체크리스트 (Yes/No 표)**

| # | 질문 | 기대 |
|---|------|------|
| 1 | Domain 객체를 `Mock()`/`MagicMock()`으로 대체하지 않았는가? | Yes |
| 2 | 판정 로직을 Boundary·테스트에 중복 설계하지 않았는가? | Yes |
| 3 | E001~E005(또는 UI 에러 emit)를 Logic RED 플랜에 넣지 않았는가? | Yes |
| 4 | `failed_lines` ID가 SSOT 집합만 사용하는가? | Yes |

---

## 보고 형식 (전체 템플릿)

```markdown
Phase: red | Layer: entity | Track: Logic
— <세션 주제 한 줄>

## 1. C2C (Rule1~3)
| Rule | PRD FR (인용) | To-Do (1개) | Test ID | Given | When | Then |
...

## 2. Track B (Logic)
| Test ID | 대상 함수 | Given → Then | Invariant | Expected RED Failure |
...

## 3. 테스트 플랜
| 항목 | 값 |
...

## 4. ECB·Mock 점검
...

---
/red-skeleton 으로 넘길 준비됐다.
```

**완료 한 줄 (필수, 마지막 줄):**

```
/red-skeleton 으로 넘길 준비됐다.
```

---

## 금지 (본 Command 위반)

| 금지 | 이유 |
|------|------|
| `src/` **어떤 파일도** 수정·생성 | GREEN 전용; Ask 단계는 설계만 |
| `tests/` **어떤 파일도** 생성·수정 | `/red-skeleton` 전용 |
| GREEN / REFACTOR 구현·언급(실행) | Phase 혼합 금지 |
| `@pytest.mark.skip`, `xfail`, assert 완화·테스트 삭제 | RED 회피 |
| Domain Mock (Logic Track) | 도메인 계약 왜곡 |
| E001~E005 emit 기대 (Logic Track) | Boundary 관심사 혼입 |
| Boundary·Solver·GUI 구현 플랜 확장 | 요청 범위 밖 (명시적 세션 제외 시) |

---

## 참고 (SSOT)

| 문서 | 용도 |
|------|------|
| `docs/PRD.md` | FR-* 요구사항 (없으면 Report·`.cursorrules` 대용) |
| `.cursorrules` | 도메인·API·ECB·TDD·`failed_lines` |
| `Report/03.MagicSquare_Session3_Workbook_Report.md` | Mom Test·성공 기준 3개 |
| `Report/04.MagicSquare_Session4_Harness_TDD_RED_Report.md` | 하네스·기존 RED 3건·격자 |
| `.cursor/commands/red-skeleton.md` | RED 스켈레톤 (다음 단계) |
| `.cursor/commands/export-session.md` | 세션 export |
| `.cursor/commands/tdd-red.md` | AAA·격자 예시 (레거시 RED) |

---

## 트리거

다음으로 호출하면 **이 Command만** 따른다 (파일 생성 없음):

```
/red-test-plan
```

추가 인자 없이 **블록 1~4 표**와 완료 한 줄을 출력한다.
