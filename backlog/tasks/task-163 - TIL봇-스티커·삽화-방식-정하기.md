---
id: TASK-163
title: TIL봇 스티커·삽화 방식 정하기
status: Done
assignee: []
created_date: '2026-12-03T13:24:00Z'
updated_date: '2026-12-03T14:55:00Z'
labels: []
milestone: m-17
dependencies: []
ordinal: 10000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
얼굴 없는 마크를 스티커·삽화에서 어떻게 쓸지 정한다(doc-6 §2 표현 원칙 — 마크를 장면 속 사물로, 팔다리·눈 금지). 시안 몇 장으로 사용자 확인 후 publish-til 삽화 레시피와 AGENTS.md §2-3 을 고친다.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 스티커 방식이 정해진다(세트를 만들지 않고 필요하면 마크 아이콘 하나)
- [x] #2 삽화에서 리브 대신 무엇을 쓸지가 AGENTS.md·doc-6 에 반영된다
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-03 완료. 사용자 결정: 리브처럼 스티커를 여러 개 만들 필요 없고 적당한 아이콘으로 충분하다. 상황마다 1:1 로 맞추는 게 더 이상하다.
- AC 를 결정 내용에 맞게 바꿨다(원래: 스티커 세트 시안 선택·삽화 프롬프트에 TIL봇 마크).
- doc-6 §1·§2·§4, AGENTS.md §2-2 이미지·§2-3 머리말에 반영: 스티커 세트 없음, 필요하면 마크 아이콘(tilbot-avatar.svg) 하나, 삽화는 주제 그림이고 TIL봇을 넣지 않는다. publish-til 삽화 레시피는 원래 캐릭터를 넣지 않아 고칠 것이 없었다.
- 만들어 본 시안 8장(벡터 4·codex 4)은 비커밋 캐시(~/.cache/tilbot-stickers)였고 지웠다.
<!-- SECTION:NOTES:END -->
