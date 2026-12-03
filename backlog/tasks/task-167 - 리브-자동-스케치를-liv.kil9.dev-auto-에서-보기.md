---
id: TASK-167
title: 리브 자동 스케치를 liv.kil9.dev/auto 에서 보기
status: Done
assignee: []
created_date: '2026-12-03T14:06:00Z'
updated_date: '2026-12-03T14:24:00Z'
labels: []
milestone: m-16
dependencies: []
ordinal: 14000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
지금은 tailnet 미리보기 서버(18151/18443)로만 본다. nuc14 에서 정적 서버로 자동 스케치 갤러리를 띄우고 Cloudflare Tunnel 로 liv.kil9.dev 에 붙이되, 비공개 그림이므로 반드시 Cloudflare Access(이메일 OTP) 게이트를 먼저 건다(kil9dev-infra access/·tunnel/·dns/). kil9-design-style 에 맞춰 갤러리 화면을 다듬는다. 그림·상세는 공개 저장소인 이곳에 두지 않는다.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 liv.kil9.dev 가 Access 게이트 뒤에 있다(비로그인 요청은 302)
- [x] #2 liv.kil9.dev/auto 에서 자동 스케치 갤러리가 열리고 매 실행 뒤 갱신된다
- [x] #3 갤러리가 kil9-design-style 기조로 다듬어져 있다
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
kil9dev-infra 884406c: Access(본인 이메일만) → DNS CNAME → 302 확인 → 터널 ingress(127.0.0.1:18110) 순서로 붙였다. origin 은 nuc14 systemd user 유닛 liv-serve(~/jobs/liv-sketch/serve.py) — /auto/ 아래만 내보내고 나머지는 /auto/ 로 돌린다(경로 정규화). 갤러리는 sketch.py render_gallery 가 매 실행 뒤 design/liv-private/auto/index.html 로 다시 만든다(틀 ~/jobs/liv-sketch/gallery_template.html): 날짜·배치 최신 위 masonry, GPT/Gemini 거르기, 누르면 크게 보기 + 프롬프트. 비로그인 https://liv.kil9.dev/auto/ 는 302(Access 로그인).
<!-- SECTION:NOTES:END -->
