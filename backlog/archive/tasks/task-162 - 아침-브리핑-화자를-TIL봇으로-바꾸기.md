---
id: TASK-162
title: 아침 브리핑 화자를 TIL봇으로 바꾸기
status: Done
assignee: []
created_date: '2026-12-03T13:24:00Z'
updated_date: '2026-12-03T14:27:00Z'
labels: []
milestone: m-17
dependencies:
  - TASK-160
ordinal: 9000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
자동 발행 잡(nuc14 ~/jobs/liv-briefing, p/briefing/)의 화자를 TIL봇으로 바꾼다. 말투는 doc-6 §3(건조한 위트). 산책 노트 발췌를 쓰는 부분은 리브 몫이라 걷어낼지 정한다.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 다음 발행분부터 TIL봇 말투·아바타로 나간다
- [x] #2 높임 여부 등 세부를 시안으로 사용자에게 확인한다
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-03 완료.
- 결정(사용자, 시안 3종 중 선택): 존댓말 '-요', 호칭 없음. 산책 노트 발췌는 doc-6 대로 리브 몫이라 걷어냈다.
- compose.py: 화자 규칙을 TIL봇(건조한 위트, '-요', 호칭·이모지·느낌표 금지)으로 교체, liv_notes() 와 프롬프트의 산책 노트 절 삭제. JSON 필드 이름 liv 는 상태·followup 호환을 위해 유지.
- recap.py/recap.html: 화자 규칙 교체, 마무리 블록을 .tilbot + 인라인 마크({{MARK}})로.
- render.py: tilbot_mark() 추가. 히어로 리브 스티커 → 56px 마크(.mark-hero), 항목 한마디 → .tilbot 블록(표정 순환 제거).
- template/item/item-rest/archive.html: 제목 '아침 브리핑', 버튼·안내 문구 TIL봇, .liv CSS → .tilbot(외곽선 다크 반전). run.sh/recap.sh 커밋 메시지에서 '리브' 제거.
- p/liv-briefing(브리핑 소개): 리브 블록 → TIL봇 블록, footer '리브 소개' → 'TIL봇 소개'(/p/tilbot/). 루트 사이드바 브리핑 줄 'TIL봇이 아침마다…'.
- 검증: 2026-12-03 상태 JSON 으로 ~/.cache 복사본에 render.py 를 돌려 라이트·다크 렌더 확인(.tilbot 3개, '리브' 0회). 새 프롬프트 조립 확인, recap import 확인. site-check 새 위반 0.
- 남은 확인: 새 말투 실물은 2026-12-04 08:40 재료 생성·09:00 발행이 첫 회차다. Slack 발행 알림(announce.py, liv 프로필 토큰)은 TASK-164 몫.
<!-- SECTION:NOTES:END -->
