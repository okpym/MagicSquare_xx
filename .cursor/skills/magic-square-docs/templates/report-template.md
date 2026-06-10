# MagicSquare_XX — {{TITLE}}

**문서:** `Report/{{NN}}.MagicSquare_{{TOPIC}}_Report.md`  
**프로젝트:** MagicSquare_XX (4×4 Magic Square, ECB)  
**작성 기준:** {{SESSION_BASIS}}  
**상태:** 초안  
**선행 문서:** {{PRIOR_DOCS}}

---

## 1. Executive Summary

{{EXECUTIVE_SUMMARY}}

Mom Test(대각 누락 → 재검산) · ECB Control `validate_lines` · ARRR TDD 맥락을 3~5문장으로 연결한다.

---

## 2. ARRR 세션 요약

| 단계 | Command | 결과 |
|------|---------|------|
| Ask | `/red-test-plan` | {{ARRR_PLAN}} |
| Ask | `/red-skeleton` | {{ARRR_SKELETON}} |
| Respond | `/green-minimal` | {{ARRR_GREEN}} |
| Respond | `/golden-master` | {{ARRR_GOLDEN}} |
| Reflect | `/refactor-smell` | {{ARRR_SMELL}} |
| Reflect | `/refactor-safe` | {{ARRR_SAFE}} |

---

## 3. 도메인·API (확정)

| 항목 | 값 |
|------|-----|
| 격자 | 4×4, 빈 칸 = 0 |
| 값 | 1~16 |
| 마법 상수 | 34 (`src/constants.py`) |
| 10선 | R1~R4, C1~C4, D1, D2 |

```python
validate_lines(grid) -> {"status": "pass"|"fail"|"incomplete", "failed_lines": [...]}
```

---

## 4. Test Loop

| Test ID | 함수 | Phase | pytest | golden |
|---------|------|-------|--------|--------|
| T-LOG-001 | {{TEST_001}} | {{PHASE_001}} | {{PYTEST_001}} | {{GOLDEN_001}} |
| T-LOG-002 | {{TEST_002}} | {{PHASE_002}} | {{PYTEST_002}} | {{GOLDEN_002}} |
| T-LOG-003 | {{TEST_003}} | {{PHASE_003}} | {{PYTEST_003}} | {{GOLDEN_003}} |

---

## 5. ECB 매핑

| 계층 | 파일 | 상태 |
|------|------|------|
| Entity | `constants.py`, `magic_square.py` | {{ENTITY_STATE}} |
| Control | `validate_lines.py` | {{CONTROL_STATE}} |
| Boundary | — | 범위 외 |

---

## 6. Cursor 산출물

| 구분 | 경로 |
|------|------|
| Commands | `.cursor/commands/red-test-plan.md` … `refactor-safe.md` |
| Skills | `.cursor/skills/magic-square-tdd/`, `magic-square-docs/` |
| Rules | `.cursorrules` |

---

## 7. Open Questions

{{OPEN_QUESTIONS}}

---

## 8. References

- `docs/PRD.md`
- `.cursorrules`
- `Report/{{PRIOR_REPORT}}`
- `Prompting/{{PRIOR_PROMPTING}}`
- `.cursor/commands/export-session.md`
