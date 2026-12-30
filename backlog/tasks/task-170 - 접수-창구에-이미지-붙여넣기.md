---
id: TASK-170
title: 접수 창구에 이미지 붙여넣기
status: Done
assignee: []
created_date: '2026-12-30T02:26:00Z'
updated_date: '2026-12-30T03:09:00Z'
labels: []
dependencies: []
ordinal: 14000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
접수 화면(inbox.kil9.dev, p/submit)에 이미지를 붙여넣거나 골라 올리고, til-inbox 워처가 받아 에이전트에게 조사 참고용으로 읽힌다. 코드는 ~/work/kil9/til-inbox.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 두 접수 화면에서 이미지를 붙여넣기·파일 선택으로 4장까지 붙이고 미리보기에서 뺄 수 있다
- [x] #2 이미지는 비공개 접수 이슈의 코멘트에만 저장되고 워처가 파일로 되살려 샌드박스에 읽기 전용으로 넣는다
- [x] #3 이미지 없는 접수와 watcher/test-run.sh 가 그대로 통과한다
- [x] #4 inbox.kil9.dev 에 배포한다
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
저장은 이슈 코멘트의 base64 조각이다. PAT 에 Contents 쓰기를 주면 토큰이 샜을 때 cron 이 실행하는 watcher/run.sh 를 고칠 수 있어 택하지 않았다. 이미지는 조사 참고로만 쓰고 글에 싣지 않는다(2026-12-30 사용자 결정). 형식과 이유는 til-inbox README 의 접수 이슈 규약.

2026-12-30 배포. 모의 GitHub API 로 브라우저부터 fetch-images.py 까지, 실제 샌드박스에서 이미지 읽기 전용 접근을 확인했다. 실제 PAT 와 폰으로 하는 첫 접수는 아직 확인하지 않았다.
<!-- SECTION:NOTES:END -->
