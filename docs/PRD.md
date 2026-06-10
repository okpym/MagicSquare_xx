# MagicSquare_XX — Product Requirements Document (PRD)

**문서:** `docs/PRD.md`  
**프로젝트:** MagicSquare_XX (4×4 Partial Magic Square, ECB)  
**버전:** 0.1.0  
**상태:** 초안  
**SSOT 우선순위:** 본 PRD → `.cursorrules` → `Report/`  
**최종 갱신:** 2026-06-10

---

## 1. Executive Summary

4×4 **부분 마방진**(빈 칸 2개, 값 1~16, 마법 합 34) ECB 실습에서, 학습자는 행·열·대각 합을 맞췄다고 생각했으나 **대각선 하나를 검증에서 빠뜨려** 나중에 틀림을 알게 된다. **행·열 전체를 다시 계산**하는 데 **20분 이상**을 쓴 뒤 **총 30분** 만에 끝까지 맞춘다 (Mom Test 증거, Report 01).

MagicSquare_XX는 **자동 풀이·GUI·Boundary가 아니라**, **10선(행4+열4+대각2) 제약 판정**을 ECB **Control** (`validate_lines`)과 **Test Loop**(ARRR TDD)로 구현하여, 늦은 대각 판정·전체 재검산 비용을 **코드·테스트로 재현·차단**하는 것을 목표로 한다.

---

## 2. Problem Statement

### 2.1 페르소나

4×4 부분 마방진(빈 칸 2개)을 손으로/코드로 다루는 **학습자**. 슬라이드(4.1 Magic Square) ECB 실습과 동일 과제.

### 2.2 진짜 문제 (한 문장)

행·열·대각 합을 맞췄다고 보면서 **대각선 하나를 검증에서 빠뜨려** 나중에 틀림을 알게 되고, **행·열 전체를 다시 계산**하는 데 **20분 이상**을 쓴 뒤에야 **30분 만에** 끝까지 맞출 수 있다.

### 2.3 Mom Test 증거 (인용)

| # | 인용 | 함의 |
|---|------|------|
| E1 | "행, 열, 대각선 합을 맞췄는데 **대각선 하나를 빼먹어서 20분 날렸다**" | 대각-only FAIL 회귀 필수 |
| E2 | "**다시 계산함**" → "**행, 열 모두 다시 봄**" | 10선 일괄 판정 Command 1회 |
| E3 | "**끝까지 맞춤**" / "**30분**" | 실패 조건 ≥3 고정·이름으로 드러나게 |

### 2.4 표면 문제 — 본 PRD 범위 외

| 하지 않음 | 근거 |
|-----------|------|
| 4×4 마방진 **자동 풀이 / Solver** | 막힘은 채우기 부족이 아님 |
| **Validator 앱·ECB GUI·Boundary** | 불편은 화면이 아니라 늦은 판정 |
| **20분·30분 줄이는 UX·게임화** | 증거는 분·재계산 행동 |
| **정답 두 칸 자동 출력** | 목표는 판정·실패 조건 |
| **AI 힌트** | 인터뷰에 없는 미래 가설 |

---

## 3. Goals & Success Criteria

### 3.1 제품 목표 (R-G-I-O)

| | 내용 |
|---|------|
| **Role** | 10선·1~16·빈 칸 수 위반을 **즉시 판정**하는 ECB Control |
| **Goal** | 대각선에서 늦게 깨지는 패턴 차단; "행·열 모두 다시 봄"을 **한 번의 Command**로 재현 |
| **Input** | `int[4][4]` 격자 (0=빈 칸), 빈 칸 2개, 목표 합 34 |
| **Output** | `status` + `failed_lines` — 정답 숫자·Solver·GUI **아님** |

### 3.2 성공 기준 (Mom Test 연결)

| # | 기준 | 증거 |
|---|------|------|
| SC-1 | **대각-only FAIL** synthetic 격자 1건에서 `fail` + 대각 ID 반환 | E1 |
| SC-2 | 동일 격자에 **10선 전체 판정** Command 1회로 재현 | E2 |
| SC-3 | 실패 조건 **≥3** Test Loop에 문서·테스트로 고정 | E3 |

---

## 4. Domain Definition (SSOT)

| 항목 | 정의 |
|------|------|
| 격자 | 4×4 `int[4][4]` |
| 빈 칸 | `0` |
| 값 | `1`~`16` (중복 없음, 0 제외) |
| 마법 상수 | `34` — `src/constants.py` `MAGIC_CONSTANT` only |
| 10선 | 행 R1~R4, 열 C1~C4, 대각 D1(↘), D2(↙) |
| 과제 형태 | 빈 칸 **2개** — 나머지 주어짐 |

**슬라이드 예시 격자 (부분 채움, `incomplete` 참조용)**

```
16  3  2  13
 5 10 11   0
 9  6  0  12
 4 15 14   1
```

**대각-only FAIL synthetic 격자 (T-LOG-001, Report 04)**

```
 1  1 16 16
 2 15  1 16
16  2 15  1
15 16  2  1
```

(행·열·D2=34, D1≠34)

---

## 5. Functional Requirements (FR)

### FR-001 — 10선 합 판정

**설명:** 완전히 채워진 격자에 대해 10선 각각의 합이 `MAGIC_CONSTANT`(34)인지 판정한다.

**Acceptance:**

- 합 ≠ 34인 선이 있으면 `status="fail"`.
- `failed_lines`에 해당 선 ID 포함 (`"R1"`~`"R4"`, `"C1"`~`"C4"`, `"D1"`, `"D2"`).
- Mom Test **대각-only FAIL**: 행·열·D2는 34, D1만 불일치 시 `failed_lines=["D1"]` (T-LOG-001).

---

### FR-002 — 행/열 합 위반 보고

**설명:** 행 또는 열 합이 34가 아니면 실패로 보고하고 깨진 행 ID를 반환한다.

**Acceptance:**

- R1 합=33 등 → `status="fail"`, `"R1" in failed_lines` (T-LOG-002).
- 복수 선 위반 시 `failed_lines`에 모두 포함 (순서는 구현 후 golden으로 고정).

---

### FR-003 — 빈 칸(부분 격자) incomplete

**설명:** 격자에 `0`(빈 칸)이 존재하면 완전 판정 전 `incomplete`를 반환한다.

**Acceptance:**

- 슬라이드 예시 격자(빈 칸 2개) → `status="incomplete"`, `failed_lines=[]` (T-LOG-003).
- 10선 중 0 포함 선은 판정 보류 가능 (현재 테스트 계약: `failed_lines` 빈 배열).

---

### FR-004 — 값 범위·중복 (Practice Goal)

**설명:** 0을 제외한 채워진 칸은 1~16이며 중복이 없어야 한다.

**Acceptance:**

- 1~16 밖 값 또는 중복 → `status="fail"` (Test ID T-LOG-004+, RED 묶음별 도입).
- 대각-only synthetic은 중복 포함 — **값 Rule 테스트는 별도 격자** 사용 (Report 04 Open Question).

---

### FR-005 — 빈 칸 수

**설명:** 과제 SSOT는 빈 칸 **정확히 2개**.

**Acceptance:**

- 빈 칸 수 ≠ 2 (완전 채움·3개 이상 등) → `status="fail"` 또는 별도 Rule (Test Loop에 이름 고정).

---

### FR-006 — API 계약 (Control)

**설명:** 판정 진입점은 단일 Command `validate_lines`.

```python
validate_lines(grid: Grid) -> ValidateLinesResult

class ValidateLinesResult(TypedDict):
    status: Literal["pass", "fail", "incomplete"]
    failed_lines: list[str]
```

| `status` | 조건 |
|----------|------|
| `pass` | 10선 합=34, 값·빈 칸 규칙 충족, 빈 칸 0개 |
| `fail` | 규칙 위반 |
| `incomplete` | 빈 칸(0) 존재 |

`failed_lines` ID 집합: `"R1"`~`"R4"`, `"C1"`~`"C4"`, `"D1"`, `"D2"` **만** 허용.

---

## 6. Non-Functional Requirements (NFR)

| ID | 요구 | 규칙 |
|----|------|------|
| NFR-001 | ECB 준수 | Entity: 데이터·상수만. Control: 판정만. Boundary: **미구현** |
| NFR-002 | 상수 SSOT | `34` → `constants.MAGIC_CONSTANT`; `LINE_IDS` SSOT |
| NFR-003 | 역방향 import 금지 | Entity → control/boundary import 금지 |
| NFR-004 | Logic Track 에러 코드 | **E001~E005 raise/return/emit 금지** (UI Track 전용) |
| NFR-005 | TDD | RED → GREEN → REFACTOR; assert 완화·skip·xfail 금지 |
| NFR-006 | 최소 diff | 요청 범위 밖 기능 추가 금지 |

---

## 7. ECB Architecture

| 계층 | 모듈 | 책임 | 세션 범위 |
|------|------|------|-----------|
| **Entity** | `src/constants.py` | `MAGIC_CONSTANT`, `LINE_IDS` | ✅ |
| **Entity** | `src/magic_square.py` | `Grid`, `Cell`, `MagicSquare` | ✅ 스텁 |
| **Control** | `src/validate_lines.py` | `validate_lines` Command | ✅ 핵심 |
| **Boundary** | — | UI, 입력, 출력 표시 | ❌ 범위 외 |

Control은 Entity를 받아 판정만 반환한다. Boundary에서 검증 로직을 **중복 구현하지 않는다**.

---

## 8. Test Strategy (ARRR TDD)

### 8.1 Test ID (Logic Track)

| Test ID | FR | 함수 (예) | Then 요약 |
|---------|-----|-----------|-----------|
| **T-LOG-001** | FR-001 | `test_diagonal_only_fail_reports_d1` | `fail`, `["D1"]` |
| **T-LOG-002** | FR-002 | `test_row_sum_not_34_reports_failed_row` | `fail`, `"R1" in failed_lines` |
| **T-LOG-003** | FR-003 | `test_partial_grid_with_blanks_is_incomplete` | `incomplete`, `[]` |
| T-LOG-004+ | FR-004, FR-005 | *(RED 묶음별 추가)* | 값·빈 칸 수 |

### 8.2 실패 조건 (Practice Goal ≥3)

1. 10선 중 하나라도 합 ≠ 34  
2. 값 1~16 밖 또는 중복  
3. 빈 칸(0) 수 ≠ 2  
4. 행·열만 맞고 대각선 하나 이상 불일치 (**Mom Test 핵심**)

### 8.3 ARRR Command 파이프라인

| ARRR | Phase | Command | 산출 |
|------|-------|---------|------|
| **Ask** | `red` | `/red-test-plan` | C2C 4블록 플랜 |
| **Ask** | `red` | `/red-skeleton` | `tests/` RED FAILED |
| **Respond** | `green` | `/green-minimal` | RED 1묶음 PASS (`src/` 최소) |
| **Respond** | `green` | `/golden-master` | `tests/golden/{id}.approved.txt` matched |
| **Reflect** | `refactor` | `/refactor-smell` | Smell 표 |
| **Reflect** | `refactor` | `/refactor-safe` | R0N 1건, 회귀 0 |
| **Export** | — | `/export-session` | Report + Transcript + Checklist |

**Golden 포맷 (Approval):** `status` + `lines[1]~[6]` (int, 1-index, R1~C2 슬롯) + `diag` + `errors=NONE` (Logic).

### 8.4 pytest

```bash
python -m pytest tests/test_validate_lines.py -v
python -m pytest tests/test_validate_lines.py::test_diagonal_only_fail_reports_d1 -v
```

- 하네스: `pyproject.toml` — `testpaths=["tests"]`, `pythonpath=["src"]`
- **1커밋 = 1 RED 묶음** (GREEN); git commit은 사용자 요청 시만

---

## 9. Repository Layout

```
MagicSquare_XX/
├── docs/
│   └── PRD.md                 # 본 문서
├── src/
│   ├── constants.py           # Entity SSOT
│   ├── magic_square.py        # Entity
│   └── validate_lines.py      # Control
├── tests/
│   ├── test_validate_lines.py
│   ├── _approval.py           # (golden 단계)
│   └── golden/                # (golden 단계)
├── Report/                    # 세션 Report (01~04)
├── Prompting/                 # Transcript
├── .cursorrules
└── .cursor/
    ├── commands/              # ARRR Commands
    └── skills/                # magic-square-tdd, magic-square-docs
```

---

## 10. Cursor Commands & Skills (참조)

| 경로 | 용도 |
|------|------|
| `.cursor/commands/red-test-plan.md` | C2C·테스트 플랜 |
| `.cursor/commands/red-skeleton.md` | RED 스켈레톤 |
| `.cursor/commands/green-minimal.md` | 최소 GREEN |
| `.cursor/commands/golden-master.md` | Approval Test |
| `.cursor/commands/refactor-smell.md` | Smell 카탈로그 |
| `.cursor/commands/refactor-safe.md` | 안전 리팩터 |
| `.cursor/commands/export-session.md` | ARRR 세션 export |
| `.cursor/skills/magic-square-tdd/SKILL.md` | TDD 워크플로 |
| `.cursor/skills/magic-square-docs/SKILL.md` | 문서 export |

모든 Command: **슬래시명만**으로 동작, 추가 질문 없이 SSOT·채팅에서 자동 추출.

---

## 11. Implementation Status (2026-06-10)

| 항목 | 상태 |
|------|------|
| pytest 하네스 | ✅ |
| Entity `constants.py` | ✅ |
| Control `validate_lines` | 🔴 스텁 (`...`) |
| RED 테스트 3건 | ✅ (3 FAILED) |
| GREEN / REFACTOR | ⬜ 미진행 |
| Golden Master | ⬜ 미진행 |
| Boundary / Solver | ⬜ 범위 외 |

---

## 12. Open Questions

| # | 질문 | PRD 영향 |
|---|------|----------|
| OQ-1 | 30분 동안 손·종이 vs 코드 사용 | Boundary 우선순위 (범위 외) |
| OQ-2 | 어느 대각선·언제 틀림 발견 | D1 vs D2 테스트 보강 |
| OQ-3 | 확인 시 10선 전부 vs 일부 | FR-001 완전 판정 범위 |
| OQ-4 | GREEN 순서: 10선만 vs 값 Rule 동시 | RED 묶음 순서 |
| OQ-5 | `incomplete` 시 0 포함 선을 `failed_lines`에 넣을지 | FR-003 계약 |
| OQ-6 | 값 Rule 테스트용 non-duplicate 격자 | FR-004 Test ID |

---

## 13. References

| 문서 | 경로 |
|------|------|
| Problem Definition | `Report/01.MagicSquare_ProblemDefinition_Report.md` |
| Mom Test Questions | `Report/02.MagicSquare_MomTest_Questions_Report.md` |
| Session 3 Workbook | `Report/03.MagicSquare_Session3_Workbook_Report.md` |
| Session 4 Harness & RED | `Report/04.MagicSquare_Session4_Harness_TDD_RED_Report.md` |
| 프로젝트 규칙 | `.cursorrules` |
| Mom Test | Rob Fitzpatrick, *The Mom Test* |
| 슬라이드 | 4.1 Magic Square (ECB) |

---

## 14. FR ↔ Test ID Traceability

| FR | Test ID | Mom Test / SC |
|----|---------|---------------|
| FR-001 | T-LOG-001 | SC-1, E1 |
| FR-002 | T-LOG-002 | SC-2, E2 |
| FR-003 | T-LOG-003 | 슬라이드 격자 |
| FR-004 | T-LOG-004+ | SC-3 |
| FR-005 | T-LOG-005+ | SC-3 |
| FR-006 | T-LOG-001~003 | API 계약 |
