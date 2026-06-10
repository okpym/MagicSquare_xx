# Report + Transcript Export

**목적:** 현재 대화 내용을 정리해 **Report**와 **Prompting Transcript** 두 파일로 저장한다.  
**범위:** `Report/`, `Prompting/`만 생성·갱신. 코드·하네스는 건드리지 않는다.

---

## Phase 선언 (필수)

응답 **첫 줄**:

```
[EXPORT] Report + Transcript — <주제 한 줄>
```

---

## 파일명 규칙 (`01.XXX` 형식)

### 1) 일련번호 결정

`Report/`와 `Prompting/`에 있는 `NN.` 접두 파일을 확인하고, **가장 큰 NN + 1**을 사용한다.

| 폴더 | 패턴 | 예시 |
|------|------|------|
| `Report/` | `NN.MagicSquare_<Topic>_Report.md` | `04.MagicSquare_Session4_TDD_RED_Report.md` |
| `Prompting/` | `NN.cursor_<topic>_discussion.md` | `04.cursor_session4_tdd_red_discussion.md` |

- `NN`은 **두 자리** (`01`, `02`, … `09`, `10`).
- `<Topic>` / `<topic>`은 **PascalCase** / **snake_case**로 대화 주제를 짧게 표현.
- **Report와 Prompting은 같은 NN**을 쓴다.

### 2) 금지

- `01.XXX` 형식 없이 저장 (예: `report.md`, `session3.md`)
- Report만 만들고 Transcript 생략 (반대도 금지)
- 기존 NN 번호 덮어쓰기 (새 주제면 **다음 번호**)

---

## Report 작성 (`Report/NN.MagicSquare_<Topic>_Report.md`)

기존 Report(`01`~`03`)와 동일한 톤·구조를 따른다.

### 헤더 (필수)

```markdown
# MagicSquare_XX — <제목>

**문서:** `Report/NN.MagicSquare_<Topic>_Report.md`
**프로젝트:** MagicSquare_XX (4×4 Magic Square, ECB)
**작성 기준:** <이번 대화의 입력·작업>
**상태:** 초안
**선행 문서:** <관련 Report 경로, 없으면 —>

---

## 1. Executive Summary

<3~5문장. 무엇을 했고, 왜 중요한지. Mom Test·ECB·TDD 맥락 연결>

---

## 2. <본문 섹션>

<대화에서 확정된 사실·결정·산출물만. 추측·미래 계획은 Open Questions로>

---

## N. References

- `Report/...` / `Prompting/...` / `.cursorrules` 등
```

### Report에 넣을 것

- 확정된 도메인·API·결정 사항
- TDD Phase 결과 (RED/GREEN/REFACTOR) — 테스트명·pytest 결과 요약
- ECB 매핑 (Entity / Control / Boundary 범위)
- **Open Questions** — 대화에서 미해결 항목

### Report에 넣지 않을 것

- 장황한 코드 전체 (필요 시 파일 경로만)
- Transcript와 동일한 Q&A 전문 복붙

---

## Transcript Export (`Prompting/NN.cursor_<topic>_discussion.md`)

현재 세션 대화를 **User / Cursor** 교차 형식으로 export한다.

### 헤더 (필수)

```markdown
# <주제> discussion
_Exported on <YYYY-MM-DD> from Cursor — MagicSquare_XX <한 줄 설명>_

---
```

### 본문 형식

```markdown
**User**

<사용자 메시지 요약 또는 원문. 긴 코드·격자는 유지>

---

**Cursor**

<에이전트 응답 요약. Phase 선언·파일 경로·pytest 결과 포함>

---
```

- **모든 User/Cursor 턴**을 시간순으로 포함 (중요한 도구 출력·파일 생성 경로 명시).
- 마지막에 **References** — 이번 export에 포함된 선행 문서 목록.

---

## 실행 절차

1. `Report/`, `Prompting/`에서 기존 `NN.` 파일 목록 확인 → **다음 NN** 확정.
2. 대화 전체를 읽고 **주제 `<Topic>`** 한 단어~구절로 정한다.
3. **Report** 초안 작성 → `Report/NN.MagicSquare_<Topic>_Report.md` 저장.
4. **Transcript** 작성 → `Prompting/NN.cursor_<topic>_discussion.md` 저장.
5. 아래 **보고 형식**으로 사용자에게 경로를 알린다.

---

## 보고 형식

```markdown
[EXPORT] Report + Transcript — <주제 한 줄>

| 파일 | 경로 |
|------|------|
| Report | `Report/NN.MagicSquare_<Topic>_Report.md` |
| Transcript | `Prompting/NN.cursor_<topic>_discussion.md` |

## 요약
- Report: <1~2문장>
- Transcript: <몇 턴 export, NN번 문서>

## References
- <선행 Report/Prompting 목록>
```

---

## 트리거 문구 (사용자 의도)

다음과 같이 요청하면 **이 Command를 따른다**:

> Report 폴더에 보고서 생성하고, Prompting 폴더에 Transcript도 Export 해줘. 01.XXX 형식으로 저장해야 해.

번호 `01`은 **예시**이다. 실제로는 **다음 가용 NN**을 쓴다.

---

## 금지

| 금지 | 이유 |
|------|------|
| `Report/`·`Prompting/` 외 파일 임의 생성 | Export 범위 |
| git commit / push (사용자 미요청 시) | `.cursorrules` |
| Transcript 없이 Report만 | 쌍으로 export |
| assert·코드 변경 | Export 전용 Command |

## 참고 (기존 NN 예시)

| NN | Report | Prompting |
|----|--------|-----------|
| 01 | `MagicSquare_ProblemDefinition_Report` | `cursor_mom_test_workbook_discussion` |
| 02 | `MagicSquare_MomTest_Questions_Report` | `MagicSquare_MomTest_Interview_Prompt` |
| 03 | `MagicSquare_Session3_Workbook_Report` | `cursor_session3_workbook_discussion` |

다음 export는 **04**부터.
