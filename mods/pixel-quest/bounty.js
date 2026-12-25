// Pixel Quest bounties (the camp's notice board): three a day and one a week. Work fills
// some (finished quests), fishing the others. They pay light bait, never gold (the camp's
// gold income stays small). Lives in pq.eco.bounty:
//   { day: "2026-12-25", d: { q, f, u }, got: { id: 1 }, week: "2026-12-21" (its Monday), w: { q }, wgot: { id: 1 } }
// No Herdr imports, so tests/bounty.test.mjs runs it under node.
// Copyright (c) 2026 cubha. MIT License.

import { dayKey } from "./economy.js";
import { addBait } from "./fishing.js";

/** count: q finished quests, f fish landed, u fish of the uncommon grade or better. */
export const DAILY = [
  { id: "q3", text: "퀘스트 3개 끝내기", by: "작업", count: "q", need: 3, bait: 2 },
  { id: "f5", text: "물고기 5마리 낚기", by: "낚시", count: "f", need: 5, bait: 1 },
  { id: "u1", text: "드묾 이상 1마리 낚기", by: "낚시", count: "u", need: 1, bait: 1 },
];
export const WEEKLY = [{ id: "w20", text: "퀘스트 20개 끝내기", by: "작업", count: "q", need: 20, bait: 10 }];

/** The week's key: its Monday's date. */
export function weekKey(d) {
  const m = new Date(d.getFullYear(), d.getMonth(), d.getDate() - ((d.getDay() + 6) % 7));
  return dayKey(m);
}
const obj = (v) => (v && typeof v === "object" && !Array.isArray(v) ? v : {});
const num = (v) => Math.max(0, Math.floor(Number(v) || 0));
/** pq.eco.bounty for now: a new day clears the daily counts, a new week the weekly ones. */
export function readBounty(eco, now) {
  const v = obj(eco?.bounty), day = dayKey(now), week = weekKey(now);
  const sameDay = v.day === day, sameWeek = v.week === week;
  const d = sameDay ? obj(v.d) : {}, w = sameWeek ? obj(v.w) : {};
  return { day, d: { q: num(d.q), f: num(d.f), u: num(d.u) }, got: sameDay ? { ...obj(v.got) } : {}, week, w: { q: num(w.q) }, wgot: sameWeek ? { ...obj(v.wgot) } : {} };
}
const put = (eco, bounty) => ({ ...eco, bounty });

/** A finished quest counts for the day and the week. */
export function onQuest(eco, now) {
  const b = readBounty(eco, now);
  return put(eco, { ...b, d: { ...b.d, q: b.d.q + 1 }, w: { ...b.w, q: b.w.q + 1 } });
}
/** A landed fish of grade g (0 common .. 3 legendary). */
export function onCatch(eco, g, now) {
  const b = readBounty(eco, now);
  return put(eco, { ...b, d: { ...b.d, f: b.d.f + 1, u: b.d.u + (g >= 1 ? 1 : 0) } });
}
/** The board: the daily three, then the weekly one, each with { have (up to need), done, got, weekly }. */
export function list(eco, now) {
  const b = readBounty(eco, now);
  const row = (x, counts, got, weekly) => ({ ...x, have: Math.min(x.need, counts[x.count]), done: counts[x.count] >= x.need, got: Boolean(got[x.id]), weekly });
  return [...DAILY.map((x) => row(x, b.d, b.got, false)), ...WEEKLY.map((x) => row(x, b.w, b.wgot, true))];
}
/** How many are done and not yet claimed. */
export const claimable = (eco, now) => list(eco, now).filter((x) => x.done && !x.got).length;
/** Takes a finished bounty's bait. */
export function claim(eco, id, now) {
  const x = list(eco, now).find((r) => r.id === id);
  if (!x) return { eco, ok: false, msg: "그런 현상금이 없습니다." };
  if (x.got) return { eco, ok: false, msg: "이미 받았습니다." };
  if (!x.done) return { eco, ok: false, msg: "아직 채우지 못했습니다." };
  const b = readBounty(eco, now), key = x.weekly ? "wgot" : "got";
  return { eco: addBait(put(eco, { ...b, [key]: { ...b[key], [id]: 1 } }), x.bait), ok: true, msg: `빛 미끼 ${x.bait}개를 받았습니다.` };
}
