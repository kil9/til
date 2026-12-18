---
id: TASK-168
title: 홈과 대표 이미지 없는 글의 공유 미리보기를 TIL봇으로 교체
status: Done
assignee: []
created_date: '2026-12-18T17:01:00Z'
updated_date: '2026-12-18T17:02:00Z'
labels: []
dependencies: []
ordinal: 12000
---

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 공통 JPEG를 TIL봇 마크로 생성한다
- [x] #2 홈과 공통 이미지 사용 페이지에 버전이 붙은 OG URL을 넣고 개별 이미지는 유지한다
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
홈과 공통 이미지 사용 페이지 44곳에 TIL봇 JPEG의 SHA-256 앞 12자리를 버전으로 적용했다. 개별 이미지 103곳 유지, 148곳의 OG 태그 및 재생성 일치 확인. site-check에서 별건인 11월 25일 브리핑 누락 링크 5건을 발견했다.
<!-- SECTION:NOTES:END -->
