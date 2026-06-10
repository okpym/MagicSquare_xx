# Refactor Safe — ARRR R단계 (Reflect = Smell ②)

**역할:** `/refactor-smell`의 **Safe Refactor ID 1건**만 실행한다. **동작 불변**, 전 테스트 PASS 유지.  
**범위:** `src/`·`tests/` 최소 diff. 기능 추가·API 변경 금지.  
**전제:** Smell 표 존재 + refactor 전 **전체 pytest PASS**.

> **Track A (Boundary):** Layer만 `boundary`로 바꾸면 동일 절차·금지 규칙을 재사용한다.

---

## Phase 선언 (필수)

응답 **첫 줄**:

```
Phase: refactor | Layer: entity | Track: Logic
```

**한 줄 목표:**

```
— Safe Refactor: R0N · <Smell ID> · <한 줄 변경>
```

---

## 입력 없이 동작

`/refactor-safe` 만 호출해도 동작한다. **추가 인자·질문 없이** Smell 표에서 **우선순위 1번 R0N** 1건만 실행한다.

| 우선순위 | 소스 | 추출 |
|----------|------|------|
| 1 | 채팅·`/refactor-smell` 보고 | `R01` 등 Safe Refactor ID |
| 2 | Smell 표 | 심각도 Med 이하 우선 1건 |
| 3 | `docs/PRD.md` | 범위 외 변경 차단 |

---

## 절차 (순서 고정)

| # | 단계 | 내용 |
|---|------|------|
| **1** | **Baseline PASS** | refactor 전 전체 `pytest` PASS 기록 |
| **2** | **R0N 1건 적용** | Smell 표의 Safe Refactor만 — **동작·공개 API 동일** |
| **3** | **회귀 확인** | 단일 → 파일 → `tests/` 전체 PASS |
| **4** | **golden matched** | `-k golden` 있으면 UPDATE_GOLDEN 없이 PASS |

### Baseline / 회귀 명령

```bash
# Baseline & 회귀 (전체)
python -m pytest tests/ -v

# golden (있을 때)
python -m pytest tests/ -k golden -v
```

**회귀 FAILED:** 변경 **즉시 롤백** 또는 수정 후 재실행. 보고는 PASS 후에만.

---

## Safe Refactor 허용·금지

| 허용 | 금지 |
|------|------|
| private 함수 추출 (`_sum_line`, `_line_cells`) | `validate_lines` 시그니처·반환 키 변경 |
| `MAGIC_CONSTANT`·`LINE_IDS` 사용 정리 | 매직넘버 새로 도입 |
| 테스트 Arrange → `conftest` 픽스처 | assert 완화 |
| 중복 제거·이름 개선 | E001~E005 도입 |
| 주석 정리 (비자명 Rule만) | Solver·Boundary·GUI |

| ECB | 규칙 |
|-----|------|
| Entity | boundary/control import 금지 |
| Control | 판정만; Boundary import 금지 |

---

## 1커밋 원칙 (사용자 요청 시만)

- **1커밋 = 1 Safe Refactor ID (R0N)**.
- 사용자가 "커밋해줘"라고 명시할 때만.
- 메시지 예: `refactor: R01 extract line sum helper`

---

## 보고 형식

```markdown
Phase: refactor | Layer: entity | Track: Logic
— Safe Refactor: R01 · S01 · 10선 순회 헬퍼 추출

## 적용
| 항목 | 값 |
|------|-----|
| Smell ID | S01 |
| Safe Refactor ID | R01 |
| 변경 파일 | `src/validate_lines.py` |

## pytest
| 시점 | 명령 | 결과 |
|------|------|------|
| Before | `pytest tests/ -v` | N passed |
| After | `pytest tests/ -v` | N passed (회귀 0) |
| Golden | `pytest -k golden -v` | matched / N/A |

## diff 요약
- …

## 남은 Smell
- R02: S04 …

## 다음
- `/refactor-smell` 재실행 또는 `/export-session`
```

---

## 금지

| 금지 | 이유 |
|------|------|
| R0N **2건 이상** 동시 적용 | 회귀 원인 분리 불가 |
| RED/GREEN 로직 추가 | Phase 혼합 |
| assert 완화·skip·xfail | 품질 회피 |
| golden 수동 수정 | Approval 무력화 |
| API·FR 범위 밖 기능 | PRD·`.cursorrules` |
| **git commit / push** (사용자 미요청 시) | `.cursorrules` |

---

## 참고 (SSOT)

| 문서 | 용도 |
|------|------|
| `.cursor/commands/refactor-smell.md` | Smell·R0N 목록 |
| `.cursor/commands/golden-master.md` | golden 회귀 |
| `docs/PRD.md` | 범위 |
| `.cursorrules` | ECB·TDD |

---

## 트리거

```
/refactor-safe
```

Smell 표 **우선 1건(R0N)** 만 리팩터하고 전 테스트 PASS를 확인한 뒤 보고한다.
