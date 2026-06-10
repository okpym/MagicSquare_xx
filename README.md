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

| Test ID | 검증 |
|---------|------|
| T-LOG-001 | 대각-only FAIL → `fail`, `["D1"]` |
| T-LOG-002 | 행 합 ≠ 34 → `fail`, R1 |
| T-LOG-003 | 빈 칸 2개 → `incomplete`, `[]` |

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
