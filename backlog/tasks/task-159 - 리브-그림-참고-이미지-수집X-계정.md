---
id: TASK-159
title: 리브 그림 참고 이미지 수집(X 계정)
status: To Do
assignee: []
created_date: '2026-12-03T10:03:00Z'
labels: []
milestone: m-16
dependencies: []
ordinal: 6000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
m-16 의 리브 그림 자동 생성(nuc14 ~/jobs/liv-sketch)은 하루 2장 중 1장을 참고 이미지로 그리게 돼 있지만, 참고 이미지 폴더(~/jobs/liv-sketch/comp-refs/)가 비어 있다. 비공개 저장소 kil9/liv 의 design/liv-private/comp-sources.md 에 적은 X 계정들에서 그림을 골라 넣는다. 상세(고르는 기준·파일 이름 규칙)는 그 파일과 kil9/liv doc-2 §4 가 정본이다. 그림과 상세는 공개 저장소인 이곳에 두지 않는다.

막힌 점(2026-12-03): X 는 로그인이 필요하다. 비밀번호 입력·쿠키 추출은 하지 않으므로 사용자가 로그인해 둔 Chrome 을 Claude in Chrome 확장으로 써야 한다. 사용자가 확장 설치·X 로그인을 했는데도 list_connected_browsers 가 빈 목록이었다. 다음 시도: 세션에서 /chrome 실행, 확장의 claude.ai 계정이 personal 프로필과 같은지 확인, Chrome 재시작.
대안: 사용자가 그림을 대화창에 붙이면 그대로 comp-refs/ 에 넣는다. 내려받기 전에 고른 목록을 사용자에게 확인받는다.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Claude in Chrome 확장이 세션에 연결된다(list_connected_browsers 에 브라우저가 보인다)
- [ ] #2 comp-sources.md 의 계정들에서 고른 그림이 comp-refs/ 에 계정마다 2-3장씩 들어 있다
- [ ] #3 liv-sketch 수동 실행에서 참고 이미지를 쓴 컷이 하나 이상 생성된다
<!-- AC:END -->
