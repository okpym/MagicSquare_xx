---
name: magic-square-tdd
description: >-
  MagicSquare_xx ARRR TDD 워크플로. /red-test-plan, /red-skeleton, /green-minimal,
  /golden-master, /refactor-smell, /refactor-safe Command를 Phase에 맞게 적용할 때 사용.
  validate_lines, ECB, pytest RED-GREEN-REFACTOR 실습 시 자동 참조.
---

# MagicSquare TDD — ARRR Skill

4×4 부분 마방진 **10선 판정** (`validate_lines`) ECB Control TDD. Solver·GUI·Boundary는 범위 외.

## SSOT (읽기 순서)

1. `docs/PRD.md` — FR-* (없으면 `Report/03`·`04` + `.cursorrules`)
2. `.cursorrules` — 도메인·API·TDD·`failed_lines`
3. `.cursor/commands/*.md` — Phase별 Command 본문

## ARRR ↔ Command 매핑

| ARRR | Phase 선언 | Command | 파일 범위 |
|------|------------|---------|-----------|
| **Ask** | `Phase: red \| Layer: entity \| Track: Logic` | `/red-test-plan` | 출력만 (4블록 표) |
| **Ask** | 동일 | `/red-skeleton` | `tests/` only |
| **Respond** | `Phase: green \| …` | `/green-minimal` | `src/` 최소 + `tests/` |
| **Respond** | 동일 | `/golden-master` | `tests/_approval.py`, `tests/golden/` |
| **Reflect** | `Phase: refactor \| …` | `/refactor-smell` | 읽기만 |
| **Reflect** | 동일 | `/refactor-safe` | `src/`·`tests/` 구조만 |

**Export:** `/export-session` — Report + Transcript + Checklist (코드 변경 없음)

## Phase 선언 규칙

- 응답 **첫 줄**에 파이프 형식: `Phase: <red|green|refactor> | Layer: <entity|boundary> | Track: <Logic|UI>`
- 한국어 설명, 코드·식별자 영문
- **한 Phase = 한 Command** — 혼합 금지

## 도메인 (암기용)

| 항목 | 값 |
|------|-----|
| 격자 | 4×4, 빈 칸 = 0 |
| 값 | 1~16 |
| 마법 상수 | 34 → `src/constants.py` `MAGIC_CONSTANT` |
| 10선 | R1~R4, C1~C4, D1(↘), D2(↙) |
| API | `validate_lines(grid) -> {"status", "failed_lines"}` |

## Test ID

| 패턴 | 예 |
|------|-----|
| Logic | `T-LOG-001` … |
| UI (boundary) | `T-UI-001` … |

기본 Logic 3건: 대각-only FAIL · 행 합≠34 · incomplete(빈 칸).

## Command 호출 규칙

- **슬래시명만** (`/red-test-plan` 등) — **추가 입력·질문 금지**
- SSOT·채팅·`tests/` 상태에서 자동 추출
- **git commit / push** — 사용자 명시 요청 시만

## ECB

| 계층 | 파일 | 규칙 |
|------|------|------|
| Entity | `constants.py`, `magic_square.py` | 데이터·상수; control/boundary import **금지** |
| Control | `validate_lines.py` | 판정만; Entity import 허용 |
| Boundary | — | 세션 3 미구현 |

Logic Track: **E001~E005 raise/return/emit 금지**. Domain Mock 금지.

## TDD 금지 (전 Phase)

- assert 완화, `@pytest.mark.skip`, `xfail`, 테스트 삭제로 RED 회피
- golden 수동 편집으로 matched 우회
- 이번 묶음 외 Test ID 동시 GREEN

## pytest 참고 (실행은 Command가 담당)

```bash
python -m pytest tests/test_validate_lines.py -v
python -m pytest tests/test_validate_lines.py::test_diagonal_only_fail_reports_d1 -v
$env:UPDATE_GOLDEN=1; python -m pytest tests/ -k golden -v
```

## 완료 한 줄 (Command 체인)

```
/red-test-plan → /red-skeleton → /green-minimal → /golden-master → /refactor-smell → /refactor-safe → /export-session
```

각 Command 끝의 "넘길 준비됐다" 한 줄을 따른다.
