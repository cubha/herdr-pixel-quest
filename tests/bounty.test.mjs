// The camp's bounty board: three a day, one a week, paid in light bait (mods/pixel-quest/bounty.js).
// Run: node --test tests/
import test from "node:test";
import assert from "node:assert/strict";
import * as B from "../mods/pixel-quest/bounty.js";
import { readFish } from "../mods/pixel-quest/fishing.js";
import { empty } from "../mods/pixel-quest/economy.js";

const at = (y, m, d, h = 12) => new Date(y, m - 1, d, h, 0);
const FRI = at(2026, 12, 25), SAT = at(2026, 12, 26), MON = at(2026, 12, 28);

test("three daily bounties and a weekly one, all paid in bait and none in gold", () => {
  assert.deepEqual(B.DAILY.map((b) => [b.text, b.need, b.bait, b.by]), [["퀘스트 3개 끝내기", 3, 2, "작업"], ["물고기 5마리 낚기", 5, 1, "낚시"], ["드묾 이상 1마리 낚기", 1, 1, "낚시"]]);
  assert.deepEqual(B.WEEKLY.map((b) => [b.text, b.need, b.bait, b.by]), [["퀘스트 20개 끝내기", 20, 10, "작업"]]);
  for (const b of [...B.DAILY, ...B.WEEKLY]) assert.equal(b.gold, undefined);
});

test("the week starts on Monday", () => {
  assert.equal(B.weekKey(FRI), "2026-12-21");
  assert.equal(B.weekKey(at(2026, 12, 27)), "2026-12-21");   // Sunday
  assert.equal(B.weekKey(MON), "2026-12-28");
});

test("quests and catches fill the bounties", () => {
  let e = empty();
  e = B.onQuest(B.onQuest(e, FRI), FRI);
  e = B.onCatch(e, 0, FRI);
  e = B.onCatch(e, 2, FRI);
  const l = B.list(e, FRI);
  assert.deepEqual(l.map((b) => [b.id, b.have, b.done, b.got, b.weekly]), [["q3", 2, false, false, false], ["f5", 2, false, false, false], ["u1", 1, true, false, false], ["w20", 2, false, false, true]]);
  assert.equal(B.claimable(e, FRI), 1);
  // have never shows more than the need
  for (let i = 0; i < 9; i++) e = B.onCatch(e, 0, FRI);
  assert.equal(B.list(e, FRI)[1].have, 5);
});

test("claiming pays bait once; not before it is done", () => {
  let e = B.onCatch(empty(), 1, FRI);
  let r = B.claim(e, "q3", FRI);
  assert.deepEqual([r.ok, r.msg], [false, "아직 채우지 못했습니다."]);
  r = B.claim(e, "u1", FRI);
  assert.deepEqual([r.ok, r.msg, readFish(r.eco).bait, r.eco.gold], [true, "빛 미끼 1개를 받았습니다.", 1, 0]);
  const again = B.claim(r.eco, "u1", FRI);
  assert.deepEqual([again.ok, again.msg, readFish(again.eco).bait], [false, "이미 받았습니다.", 1]);
  assert.equal(B.claimable(r.eco, FRI), 0);
  assert.equal(B.claim(e, "nope", FRI).ok, false);
});

test("a new day clears the daily ones, a new week the weekly one", () => {
  let e = empty();
  for (let i = 0; i < 3; i++) e = B.onQuest(e, FRI);
  e = B.claim(e, "q3", FRI).eco;
  let l = B.list(e, SAT);
  assert.deepEqual([l[0].have, l[0].got, l[3].have], [0, false, 3]);
  e = B.onQuest(e, SAT);
  l = B.list(e, SAT);
  assert.deepEqual([l[0].have, l[3].have], [1, 4]);
  l = B.list(e, MON);
  assert.deepEqual([l[0].have, l[3].have], [0, 0]);
  assert.equal(readFish(e).bait, 2);   // bait stays
});

test("a broken stored value never throws", () => {
  assert.equal(B.list({ bounty: "x" }, FRI).length, 4);
  assert.equal(B.list({ bounty: { day: 3, d: null, got: [], w: "y" } }, FRI)[0].have, 0);
});
