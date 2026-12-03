---
id: TASK-165
title: 저장소 규칙의 기본 화자를 TIL봇으로 정리하기
status: Done
assignee: []
created_date: '2026-12-03T13:24:00Z'
updated_date: '2026-12-03T14:31:00Z'
labels: []
milestone: m-17
dependencies:
  - TASK-160
  - TASK-161
ordinal: 12000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
AGENTS.md(화자 절·서브에이전트 표시명 🔖 리브)·DESIGN.md·feed 기본 저자·data-author 기본값·AI-SUMMARY 사이드바 코멘트 라벨을 TIL봇 기준으로 정리한다. 리브 관련 서술은 기존 페이지 설명으로만 남긴다.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 신규 글을 쓰는 경로가 리브 대신 TIL봇을 쓰게 된다
- [x] #2 기존 리브 페이지 설명은 유지된다
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-03 완료.
- AGENTS.md §2-2 를 'TIL봇' 절로 재구성: doc-6 정본, 말투(건조한 위트 '-다' 체·호칭 없음), 산책 노트 미사용, 이미지(얼굴 없는 마크, 스티커·삽화는 TASK-163 전까지 신규 페이지에 안 얹음), .tilbot 블록. 리브 규칙(성격·톤·호칭·.liv 마크업)은 '기존 리브 페이지' 소절로 옮겨 유지. §2-3 리브 스티커에 '신규 페이지에 쓰지 않음' 머리말. 저자 기본값·화자(본인 vs TIL봇) 절·서브에이전트 이름(tilbot-<model>, 🔖 TIL봇(Opus))·구조도 문구 갱신.
- DESIGN.md: 리브 코멘트 언급을 화자 코멘트로, 저자 표시 기본값, .liv 절을 '2026-12-02 까지' 로 표시.
- site-feed.py: 피드 subtitle·기본 저자 TIL봇. data-date 가 2026-12-03T23:00(TIL봇 소개 게시) 전인 카드는 entry 에 리브를 박아 옛 글 저자를 유지(142건). sitelib 주석 갱신. PRODUCT.md·README.md 화자 서술 갱신.
- 저장소 밖(nuc14, 비버전, .bak-20261203 백업): ~/jobs/docs-ai-summary(사이드바 라벨 'TIL봇의 코멘트', 프롬프트 TIL봇 '-다' 체), ~/jobs/til-submit/run.sh(무인 접수 프롬프트를 TIL봇·doc-6 기준으로, 리브 산책 노트 발췌·.liv 말투 견본 제거). 루트 index.html 의 AI-SUMMARY 마커 안 문구는 잡이 다음 신규 페이지 때 덮어쓴다(손으로 안 고침).
- 스킬: kil9/skills publish-til 의 리브 언급 2곳 수정(b108431).
- 검증: site-check 새 위반 0, bash -n·ast 파싱 통과, feed 리브 entry 142(옛 글)·기본 TIL봇.
<!-- SECTION:NOTES:END -->
