# MagicSquare_XX — {{TOPIC}} ARRR Checklist

**문서:** `docs/checklists/{{NN}}.MagicSquare_{{TOPIC}}_Checklist.md`  
**세션:** {{SESSION_BASIS}}  
**Export NN:** {{NN}} (Report·Transcript와 동일)

---

## ARRR Command 완료

| ☐/☑ | ARRR | Command | 완료 기준 |
|-----|------|---------|-----------|
| {{CHK_PLAN}} | Ask | `/red-test-plan` | C2C 4블록 표 출력 |
| {{CHK_SKELETON}} | Ask | `/red-skeleton` | 대상 Test ID pytest **FAILED** |
| {{CHK_GREEN}} | Respond | `/green-minimal` | RED 묶음별 **PASS** (1묶음=1사이클) |
| {{CHK_GOLDEN}} | Respond | `/golden-master` | `tests/golden/{id}.approved.txt` **matched** |
| {{CHK_SMELL}} | Reflect | `/refactor-smell` | Smell 표·R0N 우선순위 |
| {{CHK_SAFE}} | Reflect | `/refactor-safe` | R0N 1건·전체 pytest **PASS** |
| {{CHK_EXPORT}} | Export | `/export-session` | Report + Transcript + 본 Checklist |

---

## Test ID 상태

| Test ID | 함수 | RED | GREEN | Golden |
|---------|------|-----|-------|--------|
| T-LOG-001 | {{FN_001}} | {{RED_001}} | {{GREEN_001}} | {{GOLD_001}} |
| T-LOG-002 | {{FN_002}} | {{RED_002}} | {{GREEN_002}} | {{GOLD_002}} |
| T-LOG-003 | {{FN_003}} | {{RED_003}} | {{GREEN_003}} | {{GOLD_003}} |

---

## ECB·품질 게이트

| ☐/☑ | 항목 |
|-----|------|
| {{GATE_CONSTANTS}} | `34` → `constants.MAGIC_CONSTANT` only |
| {{GATE_ECB}} | Entity → control/boundary import 없음 |
| {{GATE_E00X}} | Logic Track E001~E005 emit 없음 |
| {{GATE_MOCK}} | Logic Track Domain Mock 없음 |
| {{GATE_GOLDEN_EDIT}} | golden 수동 편집 없음 |
| {{GATE_REGRESSION}} | refactor 후 회귀 0 |

---

## pytest 기록 (요약)

```text
{{PYTEST_SUMMARY}}
```

---

## References

- `Report/{{NN}}.MagicSquare_{{TOPIC}}_Report.md`
- `Prompting/{{NN}}.cursor_{{topic}}_discussion.md`
- `.cursor/skills/magic-square-docs/templates/`
- `docs/PRD.md`
