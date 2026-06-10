# ARRR Session Export — Report + Transcript + Checklist

**목적:** ARRR 실습 세션을 **Report**, **Transcript**, **Checklist** 세 파일로 export한다.  
**범위:** `Report/`, `Prompting/`, `docs/checklists/`만 생성·갱신. 코드·테스트·`src/`는 건드리지 않는다.

---

## Phase 선언 (필수)

응답 **첫 줄**:

```
[EXPORT] ARRR Session — <주제 한 줄>
```

---

## 입력 없이 동작

`/export-session` 만 호출해도 동작한다. **추가 인자·질문 없이** 채팅·Phase 선언·pytest 요약·Command 산출물에서 자동 추출한다.

| 우선순위 | 소스 | 추출 |
|----------|------|------|
| 1 | 현재 채팅 | ARRR 단계·Test ID·Phase 선언 |
| 2 | `docs/PRD.md` | FR·세션 주제 |
| 3 | `.cursor/skills/magic-square-docs/templates/` | report / transcript / checklist 템플릿 |

---

## 파일명 규칙 (`NN.` 접두)

`Report/`, `Prompting/`, `docs/checklists/`에서 **가장 큰 NN + 1** (두 자리).

| 산출물 | 경로 패턴 |
|--------|-----------|
| Report | `Report/NN.MagicSquare_<Topic>_Report.md` |
| Transcript | `Prompting/NN.cursor_<topic>_discussion.md` |
| Checklist | `docs/checklists/NN.MagicSquare_<Topic>_Checklist.md` |

- Report·Transcript·Checklist는 **동일 NN**.
- 기존 NN 덮어쓰기 금지.

---

## 템플릿 (SSOT)

| 템플릿 | 경로 |
|--------|------|
| Report | `.cursor/skills/magic-square-docs/templates/report-template.md` |
| Transcript | `.cursor/skills/magic-square-docs/templates/transcript-template.md` |
| Checklist | `.cursor/skills/magic-square-docs/templates/checklist-template.md` |

템플릿 플레이스홀더를 채워 저장한다. 톤은 `Report/01`~`04`와 동일.

---

## Checklist에 넣을 ARRR 항목

| 단계 | Command | 완료 기준 |
|------|---------|-----------|
| Ask | `/red-test-plan` | C2C 4블록 출력 |
| Ask | `/red-skeleton` | RED pytest FAILED |
| Respond | `/green-minimal` | 묶음별 PASS |
| Respond | `/golden-master` | golden matched |
| Reflect | `/refactor-smell` | Smell 표 출력 |
| Reflect | `/refactor-safe` | 회귀 0 PASS |

---

## 보고 형식

```markdown
[EXPORT] ARRR Session — <주제 한 줄>

| 파일 | 경로 |
|------|------|
| Report | `Report/NN.MagicSquare_<Topic>_Report.md` |
| Transcript | `Prompting/NN.cursor_<topic>_discussion.md` |
| Checklist | `docs/checklists/NN.MagicSquare_<Topic>_Checklist.md` |

## 요약
- ARRR 단계: …
- Test ID: …
```

---

## 금지

| 금지 | 이유 |
|------|------|
| 세 파일 중 하나만 export | 쌍+Checklist 세트 |
| `src/`·`tests/` 변경 | Export 전용 |
| git commit / push (사용자 미요청 시) | `.cursorrules` |

---

## 트리거

```
/export-session
```
