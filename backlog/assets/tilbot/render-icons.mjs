#!/usr/bin/env node
/**
 * 루트 홈 화면 아이콘(apple-touch-icon·icon-192·icon-512·icon-maskable-512)을 TIL봇 마크로 굽는다
 * (TASK-161). 바탕은 kil9.dev 패밀리 아이콘의 미색 #F1EFE9 를 그대로 쓰고, 마크는 큰 크기라
 * 코멘트 아바타 판(tilbot-avatar.svg)을 쓴다. maskable 은 안전 영역(지름 80%) 안에 들도록 작게 둔다.
 * puppeteer 는 render-check.mjs 처럼 npx 캐시에서 찾는다.
 *
 *   node backlog/assets/tilbot/render-icons.mjs   # 저장소 루트에서
 */
import { createRequire } from 'node:module';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const require = createRequire(import.meta.url);
const roots = execFileSync('bash', ['-c', 'ls -d ~/.npm/_npx/*/node_modules 2>/dev/null || true'], { encoding: 'utf-8' })
  .trim().split('\n').filter(Boolean);
let entry = null;
for (const r of roots) { try { entry = require.resolve('puppeteer', { paths: [r] }); break; } catch { /* 다음 */ } }
if (!entry) { console.error('puppeteer 를 찾지 못했다'); process.exit(1); }
const { default: puppeteer } = await import(entry);

const svg = readFileSync(new URL('./tilbot-avatar.svg', import.meta.url), 'utf-8').trim();
const ICONS = [
  { file: 'apple-touch-icon.png', size: 180, ratio: 0.66 },
  { file: 'icon-192.png', size: 192, ratio: 0.66 },
  { file: 'icon-512.png', size: 512, ratio: 0.66 },
  { file: 'icon-maskable-512.png', size: 512, ratio: 0.5 },
  // Slack 앱 아이콘(512-2000px 정사각, TASK-164). 사이트 루트가 아니라 tilbot 자산 폴더에 둔다.
  { file: 'backlog/assets/tilbot/tilbot-slack-1024.png', size: 1024, ratio: 0.7 },
];

const browser = await puppeteer.launch({ args: ['--no-sandbox'] });
const page = await browser.newPage();
for (const { file, size, ratio } of ICONS) {
  await page.setViewport({ width: size, height: size, deviceScaleFactor: 1 });
  const box = Math.round(size * ratio);
  await page.setContent(`<html><body style="margin:0;width:${size}px;height:${size}px;background:#F1EFE9;display:grid;place-items:center;color:#1C1D1F">${svg.replace('<svg ', `<svg width="${box}" height="${box}" `)}</body></html>`);
  await page.screenshot({ path: file, omitBackground: false });
  console.log(file, size);
}
await browser.close();
