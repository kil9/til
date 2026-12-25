---
id: TASK-164
title: Slack 봇을 TIL봇으로 바꾸기
status: Blocked
assignee: []
created_date: '2026-12-03T13:24:00Z'
updated_date: '2026-12-25T18:54:00Z'
labels: []
milestone: m-17
dependencies: []
ordinal: 11000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
리브 이름으로 응답하던 Slack 봇의 이름·아이콘·말투를 TIL봇으로 바꾼다. 아이콘은 마크 정사각 판.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Slack 에서 TIL봇 이름·아이콘으로 응답한다
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
사람 조치 필요: Slack 앱 이름·아이콘 변경과 봇 토큰 배치는 api.slack.com 에서 관리자가 해야 한다.
조사(2026-12-03, nuc14): Hermes 리브 프로필(~/.hermes/profiles/liv/)이 없고 ~/.hermes/.env 에도 SLACK_BOT_TOKEN 이 없다. 그래서 브리핑 발행 알림(announce.py)과 til-submit 알림이 2026-10-31 부터 '토큰을 못 찾았다'로 매일 건너뛰어졌다(cron.log). 즉 지금 리브 이름으로 응답하는 봇이 이 머신에는 돌고 있지 않다.
준비해 둔 것: Slack 앱 아이콘 backlog/assets/tilbot/tilbot-slack-1024.png(미색 바탕 마크, render-icons.mjs 가 굽는다).
관리자가 할 일: (1) 리브 Slack 앱을 찾아 표시 이름을 TIL봇으로, 아이콘을 위 PNG 로 바꾼다(앱이 없으면 새로 만든다). (2) 봇 토큰을 nuc14 의 ~/.config/tilbot/.env(권한 600)에 SLACK_BOT_TOKEN= 으로 둔다.
그 뒤 에이전트가 할 일: run.sh·announce.py·til-submit/run.sh 의 알림 문구를 TIL봇 '-요' 말투로 고친 뒤, 알림 한 번을 실제로 보내 확인한다.
2026-12-26: 세 스크립트의 토큰 경로를 ~/.config/tilbot/.env 하나로 바꿨다(~/.hermes 폴백 삭제).

2026-12-26 사용자 결정: Slack 알림은 되살리지 않고 코드를 지운다. 브리핑 announce.py 와 스레드 답글 접수(thread-watch.py, cron), 리캡 알림, til-submit 워처의 notify 를 걷었다. 토큰 배치와 앱 이름·아이콘 변경은 하지 않으므로 이 태스크는 아카이브한다.
<!-- SECTION:NOTES:END -->
