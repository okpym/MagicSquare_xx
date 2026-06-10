---
name: magic-square-docs
description: >-
  MagicSquare_xx 세션 문서화. Report, Transcript, ARRR Checklist export.
  /export-session, Report/Prompting NN. 형식, Mom Test·ECB·TDD 결과 정리 시 사용.
---

# MagicSquare Docs — Session Export Skill

ARRR 실습 세션을 **Report + Transcript + Checklist** 세트로 export한다. 코드·테스트는 변경하지 않는다.

## SSOT

| 문서 | 용도 |
|------|------|
| `.cursor/commands/export-session.md` | Export Command 절차 |
| `templates/report-template.md` | Report 골격 |
| `templates/transcript-template.md` | Transcript 골격 |
| `templates/checklist-template.md` | ARRR Checklist 골격 |
| `Report/01`~`04` | 톤·헤더·Executive Summary 참고 |
| `.cursorrules` | 도메인·ECB 확정 사실 |

## 트리거

- `/export-session` — **추가 입력·질문 없이** 세 파일 생성
- 사용자: "Report + Transcript export", "세션 정리"

## 파일명 (`NN.` 두 자리)

`Report/`, `Prompting/`, `docs/checklists/` 각각 **max(NN)+1**, **동일 NN** 공유.

| 산출물 | 경로 |
|--------|------|
| Report | `Report/NN.MagicSquare_<Topic>_Report.md` |
| Transcript | `Prompting/NN.cursor_<topic>_discussion.md` |
| Checklist | `docs/checklists/NN.MagicSquare_<Topic>_Checklist.md` |

`<Topic>` PascalCase, `<topic>` snake_case.

## 실행 절차

1. 세 폴더에서 기존 `NN.` 목록 → 다음 번호 확정
2. 채팅에서 주제·ARRR 단계·Test ID·pytest 요약 추출
3. `templates/` 3종 플레이스홀더 치환 후 저장
4. `[EXPORT] ARRR Session — …` 보고 형식으로 경로 알림

## Report에 넣을 것

- Executive Summary (Mom Test·ECB·TDD 연결)
- 확정 도메인·API·ECB 매핑
- Phase별 결과: Test ID, pytest PASS/FAIL, golden matched
- 산출 파일 경로 (Command, Skill)
- **Open Questions** — 미해결만

## Report에 넣지 않을 것

- 장황한 코드 전체 (경로만)
- Transcript Q&A 전문 복붙
- 추측·범위 밖 계획

## Transcript

- User / Cursor 교차, 시간순 전 턴
- Phase 선언·파일 경로·pytest 한 줄 결과 포함
- 마지막 References

## Checklist

- ARRR 6 Command 완료 여부 ☐/☑
- Test ID T-LOG-001~003 상태
- golden·회귀·ECB 점검 항목

## 금지

- Report만 / Transcript만 (Checklist 생략 금지)
- `src/`·`tests/` 수정
- git commit / push (사용자 미요청)
- 기존 NN 덮어쓰기

## Phase 선언 (Export)

```
[EXPORT] ARRR Session — <주제 한 줄>
```

## 템플릿 위치

이 Skill 디렉터리:

```
.cursor/skills/magic-square-docs/
├── SKILL.md
└── templates/
    ├── report-template.md
    ├── transcript-template.md
    └── checklist-template.md
```
