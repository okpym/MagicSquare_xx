# Refactor Smell — ARRR R단계 (Reflect = Smell ①)

**역할:** 전 Test ID **PASS** 상태에서 **코드 냄새(Smell) 목록만** 도출한다. **파일 수정 금지.**  
**범위:** `src/`·`tests/` **읽기만**. 리팩터 실행은 `/refactor-safe`.  
**전제:** 대상 RED 묶음 GREEN·golden matched 완료 (또는 전체 `pytest` PASS).

> **Track A (Boundary):** Layer만 `boundary`로 바꾸면 동일 표·금지 규칙을 재사용한다.

---

## Phase 선언 (필수)

응답 **첫 줄**:

```
Phase: refactor | Layer: entity | Track: Logic
```

**한 줄 목표:**

```
— Smell Catalog: <대상 모듈·Test Loop 한 줄>
```

---

## 입력 없이 동작

`/refactor-smell` 만 호출해도 동작한다. **추가 인자·질문 없이** 아래를 읽고 Smell 표를 출력한다.

| 우선순위 | 소스 | 추출 |
|----------|------|------|
| 1 | `src/validate_lines.py` 등 대상 Control | 중복·매직넘버·긴 함수 |
| 2 | `tests/` | 중복 Arrange·헬퍼 부재 |
| 3 | `.cursorrules`·`docs/PRD.md` | ECB 위반 후보 |
| 4 | 채팅·GREEN 보고 | 최근 수정 파일 |

---

## Smell 카탈로그 (MagicSquare SSOT)

| ID | Smell | 탐지 힌트 | 안전 리팩터 방향 (`/refactor-safe`) |
|----|-------|-----------|-------------------------------------|
| **S01** | Duplicated 10-line loop | 행/열/대각 합산 반복 | `LINE_IDS` 순회 헬퍼 추출 |
| **S02** | Magic number | 리터럴 `34` (constants 외) | `MAGIC_CONSTANT` import |
| **S03** | Long function | `validate_lines` 30줄+ | private `_sum_line` 분리 |
| **S04** | Duplicate grid in tests | 동일 격자 2회+ | `conftest` 픽스처 |
| **S05** | ECB leak | Entity에 판정 로직 | Control로 이동 (범위 확인) |
| **S06** | Dead stub | `...`·미사용 import | 제거 |

---

## 출력 표 (필수)

| Smell ID | 위치 (파일:라인) | 증거 (한 줄) | 심각도 | Safe Refactor ID | Test ID 회귀 |
|----------|------------------|--------------|--------|------------------|--------------|
| S01 | `src/validate_lines.py` | 행4·열4 각각 for | Med | R01 | T-LOG-001~003 |
| … | … | … | Low/Med/High | R0x | … |

- **심각도:** 동작 변경 위험 기준 (High = `/refactor-safe` 1건씩).
- **Safe Refactor ID:** `/refactor-safe`에서 참조할 작업 단위 (`R01`, `R02`, …).

---

## ECB·상수 점검 (읽기 전용)

| # | 질문 | Smell 후보 |
|---|------|------------|
| 1 | `34`가 `constants.py` 외에 있는가? | S02 |
| 2 | Entity가 Control/Boundary를 import하는가? | S05 |
| 3 | E001~E005가 Logic에 있는가? | *(범위 외 버그)* |
| 4 | golden·단위 테스트 없이 바꿀 구조인가? | High 심각도 |

---

## 보고 형식

```markdown
Phase: refactor | Layer: entity | Track: Logic
— Smell Catalog: validate_lines · Test Loop T-LOG-001~003

## 전제
- pytest: N passed (전체 PASS)

## Smell 표
| Smell ID | 위치 | 증거 | 심각도 | Safe Refactor ID | Test ID 회귀 |
...

## 우선순위 (1건만 다음 실행)
- R01: S01 — 10선 순회 헬퍼

---
/refactor-safe 으로 넘길 준비됐다.
```

**완료 한 줄 (필수):**

```
/refactor-safe 으로 넘길 준비됐다.
```

---

## 금지

| 금지 | 이유 |
|------|------|
| `src/`·`tests/` **수정** | Smell 단계는 분석만 |
| 동작 변경·기능 추가 | REFACTOR-safe 전 Smell만 |
| assert 완화·테스트 삭제 | 회귀 누락 |
| RED/GREEN 재실행 혼합 | Phase 분리 |
| **git commit / push** (사용자 미요청 시) | `.cursorrules` |

---

## 참고 (SSOT)

| 문서 | 용도 |
|------|------|
| `.cursor/commands/refactor-safe.md` | Smell 1건 실행 |
| `.cursor/commands/green-minimal.md` | PASS 전제 |
| `docs/PRD.md` | FR·범위 |
| `.cursorrules` | ECB·TDD |

---

## 트리거

```
/refactor-smell
```

Smell 표와 우선 Safe Refactor ID 1건을 출력한다. **코드는 바꾸지 않는다.**
