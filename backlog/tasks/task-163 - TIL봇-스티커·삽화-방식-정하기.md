---
id: TASK-163
title: TIL봇 스티커·삽화 방식 정하기
status: In Progress
assignee: []
created_date: '2026-12-03T13:24:00Z'
updated_date: '2026-12-03T14:37:00Z'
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
- [ ] #1 스티커 기본 세트 시안을 사용자가 고른다
- [ ] #2 삽화 프롬프트에서 리브 대신 TIL봇 마크가 쓰인다
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-03 시안 8장: ~/.cache/tilbot-stickers/(vector/*.svg 4장 = 마크 도형+평면 소품, raster/*-256.webp 4장 = codex 생성+liv/diecut.py). 장면: 돋보기·서류 더미·저울·경고 콘. 사용자 선택 대기. 시안은 비커밋 캐시라 고른 뒤 backlog/assets/tilbot/ 로 옮긴다.
<!-- SECTION:NOTES:END -->
