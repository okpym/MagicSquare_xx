# MagicSquare_XX

4×4 **부분 마방진**(빈 칸 2개, 값 1~16, 마법 합 34) ECB 실습 프로젝트.  
**10선(행4+열4+대각2) 제약 판정**을 Control `validate_lines`와 ARRR TDD로 구현한다.

> Solver·GUI·Boundary는 범위 외. 상세 요구사항은 [`docs/PRD.md`](docs/PRD.md)가 SSOT이다.

---

## 왜 이 프로젝트인가

Mom Test 인터뷰에서 학습자는 행·열·대각 합을 맞췄다고 생각했지만 **대각선 하나를 검증에서 빠뜨려** 20분 이상 재검산한 뒤 30분 만에 끝까지 맞췄다.  
MagicSquare_XX는 그 **늦은 대각 판정·전체 재검산** 패턴을 테스트와 코드로 재현·차단하는 것이 목표다.

| 증거 | 함의 |
|------|------|
| "대각선 하나를 빼먹어서 20분 날렸다" | 대각-only FAIL 회귀 테스트 |
| "행, 열 모두 다시 봄" | 10선 일괄 판정 Command 1회 |
| "끝까지 맞춤 / 30분" | 실패 조건 ≥3을 Test Loop에 고정 |

---

## 도메인 (요약)

| 항목 | 값 |
|------|-----|
| 격자 | 4×4 `int[4][4]` |
| 빈 칸 | `0` |
| 값 | 1~16 (중복 없음) |
| 마법 상수 | 34 → `src/constants.py` |
| 10선 ID | R1~R4, C1~C4, D1(↘), D2(↙) |

**슬라이드 예시 격자** (`incomplete` 참조)

```
16  3  2  13
 5 10 11   0
 9  6  0  12
 4 15 14   1
```

---

## API

```python
validate_lines(grid) -> {"status": "pass"|"fail"|"incomplete", "failed_lines": [...]}
```

| `status` | 의미 |
|----------|------|
| `pass` | 10선 합=34, 규칙 충족, 빈 칸 0개 |
| `fail` | 규칙 위반; `failed_lines`에 선 ID |
| `incomplete` | 빈 칸(0) 존재 |

`failed_lines`는 `"R1"`~`"R4"`, `"C1"`~`"C4"`, `"D1"`, `"D2"` 만 사용한다.

---

## ECB 구조

| 계층 | 모듈 | 역할 |
|------|------|------|
| Entity | `constants.py`, `magic_square.py` | 상수·격자 데이터 |
| Control | `validate_lines.py` | 10선 판정 Command |
| Boundary | — | 미구현 (범위 외) |

---

## 빠른 시작

**요구:** Python ≥ 3.10, pytest

```bash
# 저장소 클론 후 프로젝트 루트에서
python -m pytest tests/test_validate_lines.py -v
```

현재 `validate_lines`는 스텁 상태이므로 RED 테스트 3건이 **FAILED**인 것이 정상이다 (세션 4 기준).

상세 Given/When/Then·RED 묶음·ECB 점검은 아래 [테스트 플랜 (Logic Track)](#테스트-플랜-logic-track)을 따른다.

---

## 테스트 플랜 (Logic Track)

[`docs/PRD.md` §8.1](docs/PRD.md) Test ID 기준. `/red-test-plan` 4블록 형식.

**Phase:** `red` · **Layer:** `entity` · **Track:** `Logic`  
**목표:** Mom Test 대각 누락·행 합 위반·부분 격자를 RED 3건으로 고정하고, 값·빈 칸 Rule은 후속 RED 묶음(T-LOG-004+)으로 확장한다.

### 1. C2C (Rule1~3)

| Rule | PRD FR (인용) | To-Do (1개) | Test ID | Given | When | Then |
|------|---------------|-------------|---------|-------|------|------|
| **Rule1** | FR-001: 10선 합=34; 대각-only FAIL 시 `["D1"]` | D1만 불일치 synthetic 격자에서 대각 ID만 보고 | **T-LOG-001** | 4×4 완전 채움 격자 — 행·열·D2 합=34, D1(↘)≠34 ([PRD §4](docs/PRD.md) synthetic) | `validate_lines(grid)` 1회 | `status="fail"`, `failed_lines=["D1"]` |
| **Rule2** | FR-002: 행/열 합≠34 → `fail` + 행 ID | R1 합=33 격자에서 깨진 행 ID 포함 | **T-LOG-002** | 4×4 완전 채움, R1 합=33 (나머지 선은 판정 대상) | `validate_lines(grid)` 1회 | `status="fail"`, `"R1" in failed_lines` |
| **Rule3** | FR-003: 빈 칸(0) 존재 → `incomplete` | 슬라이드 예시(빈 칸 2개)에서 판정 보류 | **T-LOG-003** | 4×4, 빈 칸 2개(0), 값 1~16 ([도메인 예시](#도메인-요약) 격자) | `validate_lines(grid)` 1회 | `status="incomplete"`, `failed_lines=[]` |

**후속 RED 묶음 (T-LOG-004+, FR-004·FR-005)**

| Rule | PRD FR | To-Do | Test ID (예) | Given | When | Then |
|------|--------|-------|--------------|-------|------|------|
| Rule4 | FR-004: 값 1~16·중복 없음 | 범위 밖 값 격자에서 fail | T-LOG-004 | 완전 채움, 1~16 밖 값 1칸 | `validate_lines(grid)` | `status="fail"` |
| Rule5 | FR-004: 중복 | 중복 값 격자에서 fail | T-LOG-005 | 완전 채움, 1~16 중복 1쌍 (**대각-only synthetic과 분리**) | `validate_lines(grid)` | `status="fail"` |
| Rule6 | FR-005: 빈 칸 수=2 (과제 SSOT) | 빈 칸≠2 격자에서 fail Rule | T-LOG-006 | 빈 칸 0개(완전 채움) 또는 3개 이상 — Rule 확정 후 RED | `validate_lines(grid)` | `status="fail"` (또는 incomplete와의 우선순위 golden으로 고정) |

### 2. Track B (Logic)

| Test ID | 함수 (예) | Given → Then | Invariant | Expected RED Failure |
|---------|-----------|--------------|-----------|----------------------|
| T-LOG-001 | `test_diagonal_only_fail_reports_d1` | 행·열·D2=34, D1≠34 → `fail`, `["D1"]` | 10선 ID는 R1~R4, C1~C4, D1, D2만; Control만 판정 | `AssertionError` (스텁 `None` → `TypeError` 가능) |
| T-LOG-002 | `test_row_sum_not_34_reports_failed_row` | R1 합≠34 → `fail`, `"R1" in failed_lines` | 합 34는 `constants.MAGIC_CONSTANT` SSOT | 동상 |
| T-LOG-003 | `test_partial_grid_with_blanks_is_incomplete` | 빈 칸 2개 슬라이드 → `incomplete`, `[]` | 0=빈 칸; 0 포함 선은 판정 보류 | 동상 |
| T-LOG-004+ | *(RED 묶음별 추가)* | 값·빈 칸 수 Rule | Entity import 역방향 금지; E001~E005 emit 금지 | 미작성 시 N/A |

### 3. 실행 플랜

| 항목 | 값 |
|------|-----|
| **파일 경로** | `tests/test_validate_lines.py` |
| **함수명 (현재 RED)** | `test_diagonal_only_fail_reports_d1`, `test_row_sum_not_34_reports_failed_row`, `test_partial_grid_with_blanks_is_incomplete` |
| **import** | `from validate_lines import validate_lines` (`pyproject.toml` `pythonpath=["src"]`) |
| **conftest** | 없음 (세션 4) — 필요 시 `sample_grid_d1_fail`, `sample_grid_incomplete` 등 이름만 추가 |
| **AAA** | Arrange(격자) → Act(`validate_lines`) → Assert(`status`, `failed_lines`) |
| **pytest (전체)** | `python -m pytest tests/test_validate_lines.py -v` |
| **pytest (단건)** | `python -m pytest tests/test_validate_lines.py::test_diagonal_only_fail_reports_d1 -v` |
| **RED 묶음 1** | T-LOG-001 ~ T-LOG-003 (동일 파일·1 RED 사이클) |
| **RED 묶음 2+** | T-LOG-004+ — **1커밋 = 1 RED 묶음** (GREEN 후); git commit은 사용자 요청 시만 |

**격자 SSOT (RED 3건)**

```
# T-LOG-001 — 대각-only FAIL (행·열·D2=34, D1≠34)
 1  1 16 16
 2 15  1 16
16  2 15  1
15 16  2  1

# T-LOG-002 — R1 sum=33
16  3  2 12
 5 10 11  8
 9  6  7 12
 4 15 14  1

# T-LOG-003 — 슬라이드 incomplete (빈 칸 2)
16  3  2 13
 5 10 11  0
 9  6  0 12
 4 15 14  1
```

### 4. ECB·Mock 점검

| # | 질문 | 기대 |
|---|------|------|
| 1 | Domain 객체를 `Mock()`/`MagicMock()`으로 대체하지 않았는가? | Yes — 실제 `grid` 사용 |
| 2 | 판정 로직을 Boundary·테스트에 중복 설계하지 않았는가? | Yes — `validate_lines`만 |
| 3 | E001~E005 emit을 Logic RED에 넣지 않았는가? | Yes — Logic Track 금지 |
| 4 | `failed_lines` ID가 SSOT 집합만 사용하는가? | Yes — R1~R4, C1~C4, D1, D2 |

**Practice Goal (실패 조건 ≥3, [PRD §8.2](docs/PRD.md))**

1. 10선 중 하나라도 합 ≠ 34 → T-LOG-001, T-LOG-002  
2. 값 1~16 밖 또는 중복 → T-LOG-004+  
3. 빈 칸(0) 수 ≠ 2 → T-LOG-006+  
4. 행·열만 맞고 대각선 하나 이상 불일치 (**Mom Test 핵심**) → T-LOG-001  

---

## ARRR TDD (Cursor)

Cursor에서 슬래시 Command만으로 TDD 사이클을 진행한다. 추가 입력 없이 [`docs/PRD.md`](docs/PRD.md)·채팅·코드에서 SSOT를 읽는다.

```
/red-test-plan → /red-skeleton → /green-minimal → /golden-master
  → /refactor-smell → /refactor-safe → /export-session
```

| Command | Phase | 역할 |
|---------|-------|------|
| `/red-test-plan` | Ask | C2C 설계표·테스트 플랜 (문서만) |
| `/red-skeleton` | Ask | `tests/` RED 스켈레톤 |
| `/green-minimal` | Respond | RED 1묶음 최소 구현 |
| `/golden-master` | Respond | Approval Test (golden) |
| `/refactor-smell` | Reflect | Smell 카탈로그 |
| `/refactor-safe` | Reflect | 안전 리팩터 1건 |
| `/export-session` | Export | Report + Transcript + Checklist |

규칙·스킬: [`.cursorrules`](.cursorrules), [`.cursor/skills/magic-square-tdd/`](.cursor/skills/magic-square-tdd/SKILL.md)

---

## 프로젝트 구조

```
MagicSquare_XX/
├── README.md              # 본 문서
├── docs/PRD.md            # 요구사항 SSOT
├── src/                   # Entity + Control
├── tests/                 # pytest
├── Report/                # 세션 보고서 (01~04)
├── Prompting/             # Transcript
└── .cursor/               # Commands · Skills
```

---

## 구현 현황

| 항목 | 상태 |
|------|------|
| pytest 하네스 | ✅ |
| RED 테스트 3건 | ✅ (FAILED) |
| `validate_lines` 구현 | 🔴 스텁 |
| GREEN / REFACTOR / Golden | ⬜ 미진행 |

---

## 문서

| 문서 | 설명 |
|------|------|
| [`docs/PRD.md`](docs/PRD.md) | FR/NFR, Test ID, ARRR, ECB |
| [`Report/01`](Report/01.MagicSquare_ProblemDefinition_Report.md) | Mom Test 문제 정의 |
| [`Report/03`](Report/03.MagicSquare_Session3_Workbook_Report.md) | 세션 3 워크북 |
| [`Report/04`](Report/04.MagicSquare_Session4_Harness_TDD_RED_Report.md) | 하네스·RED 결과 |
| [`.cursorrules`](.cursorrules) | 도메인·TDD·AI 규칙 |

---

## 범위 외

- 4×4 마방진 자동 풀이 (Solver)
- Validator 앱 · ECB GUI (Boundary)
- 정답 두 칸 자동 출력
- Logic Track에서 E001~E005 에러 코드 emit

---

## 라이선스 · 기여

교육용 ECB·Mom Test·TDD 실습 저장소. 기여·커밋 정책은 세션 지침 및 `.cursorrules`를 따른다.
