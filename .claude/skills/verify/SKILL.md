---
name: verify
description: 사람이 시킨 글이나 화면 파일(HTML, CSS, JS) 변경을 로컬에서 띄워 찍어 확인한다. 자동 잡의 [auto] 커밋(브리핑, 산책 노트)과 backlog, 문서만 바꾼 변경에는 돌지 않는다.
---

# til 화면 확인

빌드 없는 정적 사이트다. 저장소 루트를 로컬 서버로 띄우고 공용 캡처 스크립트로 찍는다.
브라우저는 스크립트가 알아서 고르므로 찾거나 내려받지 않고, 캡처 코드를 새로 쓰지 않는다.

대상이 아닌 것: `[auto]` 커밋(아침 브리핑은 `p/briefing/`, `p/liv-briefing/`, 산책 노트는
`p/liv-walk/`, `backlog/assets/liv-notes/`)과 `backlog/`, `*.md` 만 바꾼 변경. 이때는 그렇다고 말하고 끝낸다.

## 1. 볼 화면 정하기

`git status --porcelain` 으로 바꾼 파일을 본다. 커밋한 뒤라면 `git log` 에서 `[auto]` 가 아닌 해당 커밋의 파일을 본다.

**글 하나를 고쳤을 때**: 그 글(`2026/<slug>/` 또는 `p/<slug>/`)만. 새 글이거나 카드를 바꿨으면
루트 `/` 와 `p/archive/` 도 본다.

**공용 파일을 고쳤을 때**(`backlog/assets/relink-pages.py` 의 마커 CSS와 JS, AGENTS.md 의 공통 셸,
루트 `index.html`, 여러 글에 걸친 일괄 수정): 아래를 모두 본다. relink 를 고쳤으면 먼저 실행해 글에 반영한다.

| 경로 | 다른 점 |
|---|---|
| `/` | 루트 갤러리, 사이드바, 칩 |
| `p/archive/` | 전체 목록 |
| `404.html` | 404 화면 |
| `2026/boris-cherny-claude-code-tips/` | 표준 글: 목차, 표, SVG 도식, 코드, TIL봇 코멘트 |
| `2026/trmnl-frame/` | 사진 여러 장, `.liv` 코멘트 |
| `2026/ai-takeover-checklist/` | 목차 없는 짧은 글 |
| `2026/til-promo/` | 자체 레이아웃, 폭이 넓은 글 |

## 2. 띄우고 찍기

`pages` 줄만 1에서 고른 경로로 바꿔(루트는 `/`) **한 번의 Bash 호출**로 돌린다. 서버를 띄우고 내리는 것까지 들어 있다.

```bash
cd "$(git rev-parse --show-toplevel)"
pages=(2026/<slug>/)
port=8321; while ss -ltn "sport = :$port" | grep -q LISTEN; do port=$((port+1)); done
out=$(mktemp -d)
python3 -m http.server $port --bind 127.0.0.1 >"$out/server.log" 2>&1 & srv=$!
sleep 1
if kill -0 $srv; then
  for p in "${pages[@]}"; do
    name=$(echo "${p%/}" | tr / _)
    ~/.claude/skills/references/shot.py "http://127.0.0.1:$port/${p#/}" -o "$out/${name:-root}" --first-screen
    echo "exit $? $p"
  done
  kill $srv
fi
echo "out=$out port=$port"
```

폭 1440과 390, 라이트와 다크를 찍는다. 테마는 `prefers-color-scheme` 만 따르므로 `--theme-key` 는 필요 없다.

## 3. PNG 를 열어 보기

종료 코드와 출력만으로 통과시키지 않는다. 화면마다 `*-first.png` 네 장을 Read 로 열고,
바꾼 부분이 첫 화면 밖이면 전체 페이지 PNG 도 연다. 볼 것은 AGENTS.md 게시 전 확인 가운데 화면에 드러나는 것이다.

- 390 폭에서 가로 넘침(출력의 `가로 넘침`), 표가 스크롤 상자 안에 있는지
- 다크에서 글자, SVG, 삽화와 사진의 밝기
- 1440 폭에서 목차 레일이 본문을 침범하지 않는지
- 코멘트 블록 배치, 상단과 하단의 `← today i learned`
- `콘솔 오류` 는 내용을 읽고 이번 변경 탓인지 가른다. `cloudflareinsights.com` CORS 오류 두 줄은 로컬에서 늘 나온다

페이지 셸, relink 의 마커 CSS, `DESIGN.md` 를 고쳤으면 AGENTS.md 의 `render-check.mjs` 도 돌린다.

보고에는 본 화면, 발견한 것, 캡처 폴더의 전체 경로를 적는다.
