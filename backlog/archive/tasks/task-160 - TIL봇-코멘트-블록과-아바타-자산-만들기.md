---
id: TASK-160
title: TIL봇 코멘트 블록과 아바타 자산 만들기
status: Done
assignee: []
created_date: '2026-12-03T13:24:00Z'
updated_date: '2026-12-03T14:06:00Z'
labels: []
milestone: m-17
dependencies: []
ordinal: 7000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
신규 페이지에서 리브 .liv 대신 쓸 TIL봇 코멘트 블록을 만든다. 마크(doc-6 §2, backlog/assets/tilbot/tilbot-mark.svg)로 28·48px 아바타와 다크 판을 굽고, 16px 이하 변형(테두리·틈 굵게 또는 면만)을 정한다. 기존 122개 리브 페이지는 건드리지 않는다.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 28·48px 아바타가 라이트·다크·코멘트 회색 바탕에서 확인된다
- [x] #2 신규 페이지용 코멘트 블록 마크업·CSS 가 AGENTS.md §2-2 와 DESIGN.md 에 반영된다
- [x] #3 기존 .liv 페이지의 렌더링이 바뀌지 않는다
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-03 완료.
- 아바타: backlog/assets/tilbot/tilbot-avatar.svg(512B, 인라인 SVG). 정본 tilbot-mark.svg 는 안쪽 면을 clipPath id 로 잘라 한 페이지에 코멘트가 여럿이면 id 가 겹치므로, build-avatar.py 가 정본 치수(외접 46·테두리 4·틈 3)로 정육면체 세 면을 다각형으로 다시 그린다. 외곽선 fill=currentColor 라 다크 반전은 CSS color(#1C1D1F/#F2F2F0)로 한다. 28px 에서 1px 미만인 모서리 둥글림은 뺐다.
- 16px 이하: 테두리 8·틈 6 으로 굵힌 tilbot-mark-small.svg 로 정했다. 면만 쓰는 판도 16px 에서 읽히지만 외곽선+틈이라는 마크 특징이 사라져 버렸다. 파비콘 적용은 TASK-161.
- 검증: 정본·avatar·small·면만을 48/28/16px 로 라이트(#FFFFFF)·다크(#14171B)·코멘트 회색(#F4F6F8/#1C2127) 바탕에 puppeteer 1x·2x 렌더해 확인. 문단 2개 블록도 grid 로 쌓이는 것 확인.
- 문서: AGENTS.md §2-2 에 .tilbot 마크업·CSS, DESIGN.md 에 토큰(tilbot-note·tilbot-mark)과 컴포넌트 절 추가. 화자 전환 서술 자체는 TASK-165 몫이라 손대지 않았다.
- 기존 .liv 페이지(262개 파일)는 수정 없음 — git status 에 페이지 변경 0.
<!-- SECTION:NOTES:END -->
