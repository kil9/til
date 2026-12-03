#!/usr/bin/env python3
"""TIL봇 마크의 코멘트 아바타·작은 크기 변형을 만든다(TASK-160).

정본 tilbot-mark.svg 는 안쪽 면을 clipPath(id) 로 자르는데, 한 페이지에 코멘트가 여럿이면 같은 id 가
반복돼 문서가 무효해진다. 여기서는 안쪽 면을 정육면체 세 마름모 다각형으로 직접 그려 id 를 없앤다.
모서리 둥글림(외곽 3, 안쪽 0.5)은 28px 에서 1px 미만이라 안쪽 면만 각지게 둔다.

외곽선은 fill="currentColor" 다 — 페이지 CSS 가 color 를 #1C1D1F / 다크 #F2F2F0 으로 준다.

  python3 backlog/assets/tilbot/build-avatar.py   # 같은 디렉터리에 avatar·small·favicon svg 를 쓴다
  node backlog/assets/tilbot/render-icons.mjs      # 루트 홈 화면 PNG 아이콘을 굽는다
  cp backlog/assets/tilbot/tilbot-favicon.svg favicon.svg   # 바꾸면 참조 URL 의 ?v= 를 올린다
"""
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOP, LEFT, RIGHT = "#356857", "#2E5A4C", "#274D41"


def hexpts(r, c=50.0):
    # 꼭짓점이 위인 정육각형: 위, 오른쪽 위, 오른쪽 아래, 아래, 왼쪽 아래, 왼쪽 위
    return [(c + r * math.sin(math.radians(a)), c - r * math.cos(math.radians(a)))
            for a in (0, 60, 120, 180, 240, 300)]


def path(pts):
    return "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts) + "Z"


def mark(stroke=4.0, gap=3.0, outline=True, outer=46.0, outline_attr='fill="currentColor"', style=""):
    k = math.cos(math.radians(30))  # 변까지 거리 = 꼭짓점 반지름 * cos30
    inner = outer - stroke / k
    core = inner - gap / k if outline else outer
    t, rt, rb, b, lb, lt = hexpts(core)
    c = (50.0, 50.0)
    parts = []
    if outline:
        parts.append(f'<path {outline_attr} fill-rule="evenodd" d="{path(hexpts(outer))} {path(hexpts(inner))}"/>')
    parts += [
        f'<path fill="{TOP}" d="{path([c, lt, t, rt])}"/>',
        f'<path fill="{LEFT}" d="{path([c, b, lb, lt])}"/>',
        f'<path fill="{RIGHT}" d="{path([c, rt, rb, b])}"/>',
    ]
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">' + style + "".join(parts) + "</svg>"


VARIANTS = {
    # 코멘트 아바타(28·48px). 정본과 같은 비율.
    "tilbot-avatar.svg": mark(),
    # 16px 이하(파비콘 등): 테두리·틈을 두 배로 굵힌다. 면만 쓰는 판(outline=False)도 16px 에서
    # 읽히지만 외곽선+틈이라는 마크의 정체가 사라져 고르지 않았다(2026-12-03).
    "tilbot-mark-small.svg": mark(stroke=8, gap=6),
    # 사이트 파비콘(/favicon.svg, TASK-161). small 판에 외곽선 색을 박고 다크 탭에서 반전한다.
    "tilbot-favicon.svg": mark(stroke=8, gap=6, outline_attr='class="o"',
                               style="<style>.o{fill:#1C1D1F}@media (prefers-color-scheme:dark){.o{fill:#F2F2F0}}</style>"),
}

if __name__ == "__main__":
    for name, svg in VARIANTS.items():
        (HERE / name).write_text(svg + "\n")
        print(name, len(svg), "bytes")
