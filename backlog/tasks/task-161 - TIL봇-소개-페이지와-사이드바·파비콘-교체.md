---
id: TASK-161
title: TIL봇 소개 페이지와 사이드바·파비콘 교체
status: Done
assignee: []
created_date: '2026-12-03T13:24:00Z'
updated_date: '2026-12-03T14:24:00Z'
labels: []
milestone: m-17
dependencies:
  - TASK-160
ordinal: 8000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
루트 사이드바 a.keeper 를 TIL봇으로 바꾸고 /p/tilbot/ 소개 페이지를 만든다. 파비콘 /favicon.svg 를 TIL봇 마크로 바꾸고 ?v= 를 올린다. /p/liv-today/ 는 남겨 둘지 사용자에게 확인한다.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 사이드바·소개 페이지·파비콘이 TIL봇으로 보인다
- [x] #2 산책 노트 진입 링크 처리(리브 소개 페이지 footer)가 정해진다
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-03 완료.
결정(사용자, 2026-12-03): /p/liv-today/·sheet 는 내림(삭제) → /p/tilbot/ 으로 넘김. 산책 노트 진입 링크는 둘 다 뺌. (같은 질문에서 TASK-162 말투는 존댓말 '-요'·호칭 없음, TASK-164 는 Slack 봇을 TIL봇으로 교체로 정해졌다 — 각 태스크 notes 참고.)
- /p/tilbot/ 소개 페이지 신설(마크 96/48/28px, 왜 따로 있는가·맡는 것·마크·말투, .tilbot 블록 예시). 루트 카드 liv-today → tilbot 교체(data-icon tilbot.svg, p/icons/tilbot.svg 추가), README 표·404 맵(tilbot, liv-today 는 p/tilbot 으로) 갱신.
- /p/liv-today/·sheet/ 는 noindex + meta refresh + canonical(/p/tilbot/) 리다이렉트 파일로 교체(리브 그림 base64 제거). og/liv-today.jpg·thumbs 는 archive-thumbs 가 지웠다.
- 사이드바 a.keeper: 인라인 SVG 마크 36px, 'TIL봇 / 보고서를 정리해 올리고, 끝에 한마디 붙인다.', 외곽선 다크 반전.
- 산책 노트: 루트 footer .walk 링크·CSS 제거, liv-notes.py 템플릿 footer 에서 리브(liv-today) 링크 제거 후 render.
- 파비콘: build-avatar.py 에 tilbot-favicon.svg(small 판 + SVG 내부 다크 미디어 쿼리) 추가, 루트 favicon.svg 교체, 전 페이지 favicon.svg?v=1→2(310곳). 홈 화면 PNG 넷은 render-icons.mjs 로 미색 바탕 마크로 굽고 apple-touch ?v=4, manifest ?v=5, manifest 아이콘 ?v=4.
- AGENTS.md: 산책 노트 진입·파비콘 정본·a.keeper 서술 갱신.
- 검증: site-check 새 위반 0(기존 briefing recap 앵커 5건만), render-check /p/tilbot/·/ 위반 없음, puppeteer 로 라이트·다크 소개 페이지·사이드바 확인, /p/liv-today/sheet/ → /p/tilbot/ 리다이렉트 확인.
- 남김: p/liv-briefing(브리핑 소개)의 '리브 소개' 링크는 리다이렉트로 tilbot 에 닿는다. 문구 교체는 TASK-162. 사이드바 AI-SUMMARY '리브의 코멘트'·브리핑 링크 문구·feed 기본 저자는 TASK-162/165.
<!-- SECTION:NOTES:END -->
