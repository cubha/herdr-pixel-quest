// Pixel Quest fishing (the camp's underground waterside): twelve fish in four grades, four
// rods and four floats, and one catch's steps: wait -> bite -> reel (stop the marker inside
// the green zone the needed number of times) -> card. The numbers are the confirmed ones in
// art-src/camp/fishing/README.md. Fish are never sold for gold: they fill the fish log and
// pay for gear along with gold. Lives in pq.eco.fish:
//   { rod: 0..3, float: 0..3, stock: { f01: n }, found: { f01: 1 }, caught: { f01: n ever landed },
//     since: { f01: "2026-12-25" (the first day) }, total, bait, baitOn }
// No Herdr imports, so tests/fishing.test.mjs runs it under node.
// Copyright (c) 2026 cubha. MIT License.

import { fmt } from "./economy.js";

/** zone: the green zone's share of the bar, sweep: one there-and-back in ms, hits: stops needed. */
export const GRADES = [
  { name: "흔함", color: "#d8d2c0", zone: 0.3, sweep: 1600, hits: 2 },
  { name: "드묾", color: "#7fd08a", zone: 0.22, sweep: 1300, hits: 3 },
  { name: "희귀", color: "#6ab0ff", zone: 0.16, sweep: 1100, hits: 3 },
  { name: "전설", color: "#ffc94a", zone: 0.12, sweep: 950, hits: 4 },
];
const N = (g, rows) => rows.map(([name, note]) => ({ name, note, g }));
/** The twelve (id: the picture, art/camp/f01.png ...; g: the grade's index). */
export const FISH = [
  ...N(0, [["동굴 피라미", "어디서나 무는 은빛 잔챙이."], ["눈먼 동굴어", "빛을 본 적이 없어 눈이 없다."], ["이끼 붕어", "등에 이끼를 기르는 느긋한 붕어."], ["돌 미꾸라지", "돌 틈에 숨어 지낸다."], ["창백 가재", "물고기는 아니지만 미끼를 문다."]]),
  ...N(1, [["등불 붕어", "배가 등불처럼 빛난다."], ["뼈 물고기", "죽은 뒤에도 헤엄치는 것을 잊지 못했다."], ["횃불 송어", "옆구리의 반점이 불씨처럼 깜박인다."], ["유리 뱀장어", "속이 비쳐 물속에서는 보이지 않는다."]]),
  ...N(2, [["수정 메기", "등에 자수정이 자란다. 광부들이 탐낸다."], ["유령 잉어", "잡았다고 생각하면 손을 빠져나간다."]]),
  ...N(3, [["심연 용잉어", "호수 바닥의 주인. 본 사람이 드물다."]]),
].map((f, i) => ({ id: `f${String(i + 1).padStart(2, "0")}`, ...f }));
const BY_ID = new Map(FISH.map((f) => [f.id, f]));
export const fishOf = (id) => BY_ID.get(id) ?? null;

/** mul: the green zone's width, miss: the miss that breaks the line; gold and fish: the price. */
export const RODS = [
  { name: "낡은 낚싯대", mul: 1, miss: 2, gold: 0, fish: null },
  { name: "참나무 낚싯대", mul: 1.15, miss: 2, gold: 500, fish: { g: 0, n: 10 } },
  { name: "강철 낚싯대", mul: 1.3, miss: 3, gold: 1500, fish: { g: 1, n: 10 } },
  { name: "심연 낚싯대", mul: 1.5, miss: 3, gold: 3000, fish: { g: 2, n: 8 } },
];
/** odds: the grade chances, react: ms to press on a bite, wait: ms until a bite (from, to). */
export const FLOATS = [
  { name: "코르크 찌", odds: [0.6, 0.27, 0.1, 0.03], react: 2500, wait: [3000, 7000], gold: 0, fish: null },
  { name: "깃털 찌", odds: [0.52, 0.31, 0.13, 0.04], react: 3000, wait: [3000, 6000], gold: 300, fish: { g: 0, n: 6 } },
  { name: "수정 찌", odds: [0.44, 0.34, 0.17, 0.05], react: 3000, wait: [2000, 5000], gold: 900, fish: { g: 1, n: 6 } },
  { name: "별빛 찌", odds: [0.36, 0.36, 0.21, 0.07], react: 3500, wait: [2000, 5000], gold: 2000, fish: { g: 2, n: 5 } },
];
const GEAR = { rod: { list: RODS, word: "낚싯대" }, float: { list: FLOATS, word: "찌" } };
/** The title for a full fish log. */
export const TITLE = "심연의 낚시꾼";
/** Each hit makes the sweep this much as long; the line that broke or the fish that fled stays this long. */
const FASTER = 0.85, OVER_MS = 2200;

// ---- the state ----
const idx = (v) => Math.max(0, Math.min(3, Math.floor(Number(v) || 0)));
/** pq.eco.fish as stored, filled in (unknown fish and bad counts dropped). */
export function readFish(eco) {
  const v = eco?.fish && typeof eco.fish === "object" ? eco.fish : {};
  const stock = {}, found = {}, caught = {}, since = {};
  if (v.stock && typeof v.stock === "object") for (const k of Object.keys(v.stock)) {
    const n = Math.floor(Number(v.stock[k]) || 0);
    if (n > 0 && BY_ID.has(k)) stock[k] = n;
  }
  if (v.found && typeof v.found === "object") for (const k of Object.keys(v.found)) if (v.found[k] && BY_ID.has(k)) found[k] = 1;
  if (v.caught && typeof v.caught === "object") for (const k of Object.keys(v.caught)) {
    const n = Math.floor(Number(v.caught[k]) || 0);
    if (n > 0 && BY_ID.has(k)) caught[k] = n;
  }
  if (v.since && typeof v.since === "object") for (const k of Object.keys(v.since)) if (typeof v.since[k] === "string" && BY_ID.has(k)) since[k] = v.since[k];
  const bait = Math.max(0, Math.floor(Number(v.bait) || 0));
  return { rod: idx(v.rod), float: idx(v.float), stock, found, caught, since, total: Math.max(0, Math.floor(Number(v.total) || 0)), bait, baitOn: Boolean(v.baitOn) && bait > 0 };
}
const put = (eco, fish) => ({ ...eco, fish });
export const dexCount = (eco) => Object.keys(readFish(eco).found).length;
/** Fish in stock by grade: [common, uncommon, rare, legendary]. */
export function gradeCounts(eco) {
  const s = readFish(eco).stock;
  return GRADES.map((_, g) => FISH.reduce((a, f) => a + (f.g === g ? s[f.id] ?? 0 : 0), 0));
}

// ---- bait (from bounties; gold does not buy it) ----
export const addBait = (eco, n) => { const f = readFish(eco); return put(eco, { ...f, bait: f.bait + Math.max(0, Math.floor(n)) }); };
export const setBaitOn = (eco, on) => { const f = readFish(eco); return put(eco, { ...f, baitOn: Boolean(on) && f.bait > 0 }); };
/** One bait used (the last one turns it off). */
export function useBait(eco) {
  const f = readFish(eco);
  if (!f.bait) return eco;
  return put(eco, { ...f, bait: f.bait - 1, baitOn: f.baitOn && f.bait > 1 });
}

// ---- the draw ----
/** A float's grade chances; with light bait rare and legendary double, taken from common, then uncommon. */
export function oddsOf(float, bait) {
  const o = [...FLOATS[idx(float)].odds];
  if (!bait) return o;
  let extra = o[2] + o[3];
  o[2] *= 2; o[3] *= 2;
  for (const g of [0, 1]) { const cut = Math.min(o[g], extra); o[g] -= cut; extra -= cut; }
  return o;
}
export function rollGrade(odds, rand = Math.random) {
  let r = rand();
  for (let g = 0; g < odds.length; g++) if ((r -= odds[g]) < 0) return g;
  return odds.length - 1;
}
export function rollFish(g, rand = Math.random) {
  const of = FISH.filter((f) => f.g === g);
  return of[Math.min(of.length - 1, Math.floor(rand() * of.length))];
}

// ---- the marker ----
/** 0 -> 1 -> 0 at one speed. */
export const tri = (x) => { x %= 1; return x < 0.5 ? x * 2 : 2 - x * 2; };
/** Where the marker is (0..1): from the clock alone, so what is seen is what is judged. */
export const pos = (now, t0, period) => tri((now - t0) / period);
/** The green zone's width for a grade with a rod (never over 60% of the bar). */
export const zoneW = (g, rod) => Math.min(0.6, GRADES[g].zone * RODS[idx(rod)].mul);

// ---- one catch (ctx: { rod, float, bait: the bait is on }) ----
/** Casts: a bite comes after the float's wait. */
export function cast(now, ctx, rand = Math.random) {
  const [a, b] = FLOATS[idx(ctx.float)].wait;
  return { st: "wait", at: now + a + rand() * (b - a) };
}
const over = (now, msg) => ({ st: "over", msg, next: now + OVER_MS });
const round = (s, now, rand) => ({ ...s, zone: 0.08 + rand() * (0.84 - s.w), t0: now });
/** What the clock alone changes: the bite comes, the fish flees, the line is cast again. */
export function step(s, now, ctx, rand = Math.random) {
  if (s.st === "wait" && now >= s.at) return { st: "bite", until: now + FLOATS[idx(ctx.float)].react };
  if (s.st === "bite" && now >= s.until) return over(now, "달아났습니다. 너무 늦었습니다.");
  if (s.st === "over" && now >= s.next) return cast(now, ctx, rand);
  return s;
}
/** A click or Space. Returns { s, caught: the fish's id when it lands, bait: one bait was used }. */
export function press(s, now, ctx, rand = Math.random) {
  if (s.st === "bite") {
    const g = rollGrade(oddsOf(ctx.float, ctx.bait), rand), fish = rollFish(g, rand);
    const reel = { st: "reel", g, fish: fish.id, need: GRADES[g].hits, hits: 0, miss: 0, period: GRADES[g].sweep, w: zoneW(g, ctx.rod) };
    return { s: round(reel, now, rand), caught: null, bait: Boolean(ctx.bait) };
  }
  if (s.st === "reel") {
    const p = pos(now, s.t0, s.period), hit = p >= s.zone && p <= s.zone + s.w;
    const n = hit ? { ...s, hits: s.hits + 1, period: s.period * FASTER } : { ...s, miss: s.miss + 1 };
    if (n.hits >= n.need) return { s: { st: "card", g: n.g, fish: n.fish }, caught: n.fish, bait: false };
    if (n.miss >= RODS[idx(ctx.rod)].miss) return { s: over(now, "줄이 끊어졌습니다."), caught: null, bait: false };
    return { s: round(n, now, rand), caught: null, bait: false };
  }
  if (s.st === "card") return { s: cast(now, ctx, rand), caught: null, bait: false };
  return { s, caught: null, bait: false };
}
/** An agent waits for input: everything stops where it is (a fish on the line is let go). */
export const pause = () => ({ st: "paused" });

// ---- what a catch leaves ----
/** A landed fish: stock, the fish log (how many ever, the first day), the count. All twelve: the
 *  title, once. day: today as "2026-12-25". { eco, first, title }. */
export function landed(eco, id, day = "") {
  if (!BY_ID.has(id)) return { eco, first: false, title: null };
  const f = readFish(eco), first = !f.found[id];
  const found = { ...f.found, [id]: 1 };
  const since = first && day ? { ...f.since, [id]: day } : f.since;
  let e = put(eco, { ...f, found, since, caught: { ...f.caught, [id]: (f.caught[id] ?? 0) + 1 }, stock: { ...f.stock, [id]: (f.stock[id] ?? 0) + 1 }, total: f.total + 1 });
  let title = null;
  if (first && FISH.every((x) => found[x.id])) {
    // Titles live with the loot's (loot.js titleNow shows the latest).
    const loot = e.loot && typeof e.loot === "object" ? e.loot : {};
    const titles = Array.isArray(loot.titles) ? loot.titles : [];
    if (!titles.includes(TITLE)) { title = TITLE; e = { ...e, loot: { ...loot, titles: [...titles, TITLE] } }; }
  }
  return { eco: e, first, title };
}

// ---- gear ----
/** The next rod or float to buy (each needs the one before it), or null at the top. */
export const next = (eco, kind) => GEAR[kind].list[readFish(eco)[kind] + 1] ?? null;
/** Buys the next rod or float with gold and fish of one grade (from the biggest pile each time). */
export function buyGear(eco, kind) {
  const it = next(eco, kind), f = readFish(eco);
  if (!it) return { eco, ok: false, msg: `가장 좋은 ${GEAR[kind].word}를 이미 갖고 있습니다.` };
  const gold = Number(eco.gold) || 0;
  if (gold < it.gold) return { eco, ok: false, msg: `골드가 ${fmt(it.gold - gold)} G 모자랍니다.` };
  const have = gradeCounts(eco)[it.fish.g];
  if (have < it.fish.n) return { eco, ok: false, msg: `${GRADES[it.fish.g].name} 물고기가 ${it.fish.n - have}마리 모자랍니다.` };
  const stock = { ...f.stock }, ids = FISH.filter((x) => x.g === it.fish.g).map((x) => x.id);
  for (let k = 0; k < it.fish.n; k++) {
    let best = null;
    for (const id of ids) if ((stock[id] ?? 0) > 0 && (!best || stock[id] > stock[best])) best = id;
    stock[best] -= 1;
    if (!stock[best]) delete stock[best];
  }
  return { eco: { ...put(eco, { ...f, stock, [kind]: f[kind] + 1 }), gold: gold - it.gold }, ok: true, msg: `${it.name}를 샀습니다.` };
}
