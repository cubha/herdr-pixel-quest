// The camp's fishing: fish, grades, rods, floats, a catch's steps (mods/pixel-quest/fishing.js).
// Numbers: art-src/camp/fishing/README.md. Run: node --test tests/
import test from "node:test";
import assert from "node:assert/strict";
import * as F from "../mods/pixel-quest/fishing.js";
import { empty } from "../mods/pixel-quest/economy.js";

const seq = (...xs) => { let i = 0; return () => xs[Math.min(i++, xs.length - 1)]; };
const near = (a, b) => assert.ok(Math.abs(a - b) < 1e-9, `${a} != ${b}`);

test("twelve fish in four grades: 5 common, 4 uncommon, 2 rare, 1 legendary", () => {
  assert.equal(F.FISH.length, 12);
  assert.deepEqual([0, 1, 2, 3].map((g) => F.FISH.filter((f) => f.g === g).length), [5, 4, 2, 1]);
  assert.deepEqual(F.FISH.map((f) => f.id), ["f01", "f02", "f03", "f04", "f05", "f06", "f07", "f08", "f09", "f10", "f11", "f12"]);
  assert.equal(F.FISH[0].name, "동굴 피라미");
  assert.equal(F.FISH[11].name, "심연 용잉어");
  assert.deepEqual(F.GRADES.map((g) => [g.name, g.zone, g.sweep, g.hits]), [["흔함", 0.3, 1600, 2], ["드묾", 0.22, 1300, 3], ["희귀", 0.16, 1100, 3], ["전설", 0.12, 950, 4]]);
  assert.deepEqual(F.GRADES.map((g) => g.color), ["#d8d2c0", "#7fd08a", "#6ab0ff", "#ffc94a"]);
});

test("rods and floats: the README's numbers, 8,200 G in all, odds that add to 1", () => {
  assert.deepEqual(F.RODS.map((r) => [r.name, r.mul, r.miss, r.gold, r.fish]), [
    ["낡은 낚싯대", 1, 2, 0, null], ["참나무 낚싯대", 1.15, 2, 500, { g: 0, n: 10 }],
    ["강철 낚싯대", 1.3, 3, 1500, { g: 1, n: 10 }], ["심연 낚싯대", 1.5, 3, 3000, { g: 2, n: 8 }]]);
  assert.deepEqual(F.FLOATS.map((f) => [f.name, f.odds, f.react, f.wait, f.gold, f.fish]), [
    ["코르크 찌", [0.6, 0.27, 0.1, 0.03], 2500, [3000, 7000], 0, null], ["깃털 찌", [0.52, 0.31, 0.13, 0.04], 3000, [3000, 6000], 300, { g: 0, n: 6 }],
    ["수정 찌", [0.44, 0.34, 0.17, 0.05], 3000, [2000, 5000], 900, { g: 1, n: 6 }], ["별빛 찌", [0.36, 0.36, 0.21, 0.07], 3500, [2000, 5000], 2000, { g: 2, n: 5 }]]);
  assert.equal([...F.RODS, ...F.FLOATS].reduce((s, x) => s + x.gold, 0), 8200);
  for (const f of F.FLOATS) near(f.odds.reduce((a, b) => a + b), 1);
});

test("light bait doubles rare and legendary, taken from common", () => {
  const o = F.oddsOf(0, true);
  near(o[2], 0.2); near(o[3], 0.06); near(o[1], 0.27); near(o[0], 0.47);
  near(o.reduce((a, b) => a + b), 1);
  assert.deepEqual(F.oddsOf(0, false), [0.6, 0.27, 0.1, 0.03]);
  // the starlight float: 0.36 common is enough for the extra 0.28
  const s = F.oddsOf(3, true);
  near(s[0], 0.08); near(s[2], 0.42); near(s[3], 0.14);
});

test("a grade from the odds, a fish of that grade", () => {
  assert.equal(F.rollGrade([0.6, 0.27, 0.1, 0.03], () => 0), 0);
  assert.equal(F.rollGrade([0.6, 0.27, 0.1, 0.03], () => 0.61), 1);
  assert.equal(F.rollGrade([0.6, 0.27, 0.1, 0.03], () => 0.9), 2);
  assert.equal(F.rollGrade([0.6, 0.27, 0.1, 0.03], () => 0.999), 3);
  assert.equal(F.rollFish(0, () => 0).id, "f01");
  assert.equal(F.rollFish(0, () => 0.999).id, "f05");
  assert.equal(F.rollFish(3, () => 0.5).id, "f12");
});

test("the marker goes there and back at one speed; the zone widens with the rod, up to 60%", () => {
  assert.deepEqual([0, 0.25, 0.5, 0.75, 1].map(F.tri), [0, 0.5, 1, 0.5, 0]);
  assert.equal(F.pos(1400, 1000, 1600), 0.5);
  near(F.zoneW(0, 0), 0.3); near(F.zoneW(0, 3), 0.45); near(F.zoneW(3, 1), 0.138);
  assert.ok(F.zoneW(0, 3) <= 0.6);
});

test("the stored state is filled in and cleaned", () => {
  assert.deepEqual(F.readFish({}), { rod: 0, float: 0, stock: {}, found: {}, caught: {}, since: {}, total: 0, bait: 0, baitOn: false });
  const f = F.readFish({ fish: { rod: 9, float: -1, stock: { f01: 2.7, zzz: 3, f02: -1 }, found: { f01: 1, nope: 1 }, caught: { f01: 5, f03: "x" }, since: { f01: "2026-12-25", f02: 7 }, total: "4", bait: 2, baitOn: true } });
  assert.deepEqual(f, { rod: 3, float: 0, stock: { f01: 2 }, found: { f01: 1 }, caught: { f01: 5 }, since: { f01: "2026-12-25" }, total: 4, bait: 2, baitOn: true });
});

test("wait, bite, too late, cast again", () => {
  const ctx = { rod: 0, float: 0, bait: false };
  let s = F.cast(1000, ctx, () => 0.5);
  assert.deepEqual([s.st, s.at], ["wait", 6000]);
  assert.equal(F.step(s, 5999, ctx, Math.random).st, "wait");
  s = F.step(s, 6000, ctx, Math.random);
  assert.deepEqual([s.st, s.until], ["bite", 8500]);
  s = F.step(s, 8500, ctx, Math.random);
  assert.deepEqual([s.st, s.msg, s.next], ["over", "달아났습니다. 너무 늦었습니다.", 10700]);
  s = F.step(s, 10700, ctx, () => 0);
  assert.deepEqual([s.st, s.at], ["wait", 13700]);
});

test("a press on the bite opens the reel; hits land the fish, each one 0.85x faster", () => {
  const ctx = { rod: 0, float: 0, bait: false };
  let s = { st: "bite", until: 9000 };
  // draws: grade 0, fish f01, zone place 0 -> zone starts at 0.08
  let r = F.press(s, 7000, ctx, seq(0, 0, 0));
  s = r.s;
  assert.deepEqual([s.st, s.g, s.fish, s.need, s.hits, s.miss, s.period, s.t0], ["reel", 0, "f01", 2, 0, 0, 1600, 7000]);
  near(s.w, 0.3); near(s.zone, 0.08);
  assert.equal(r.caught, null);
  // pos 0.25 at t0 + 200ms: inside 0.08..0.38
  r = F.press(s, 7200, ctx, seq(0));
  s = r.s;
  assert.deepEqual([s.st, s.hits, s.miss, s.t0], ["reel", 1, 0, 7200]);
  near(s.period, 1360);
  r = F.press(s, 7200 + 170, ctx, seq(0));   // pos 0.25 again
  assert.deepEqual([r.s.st, r.s.fish, r.caught], ["card", "f01", "f01"]);
  // the card: a press casts again
  const again = F.press(r.s, 9000, ctx, seq(0));
  assert.deepEqual([again.s.st, again.s.at, again.caught], ["wait", 12000, null]);
});

test("misses break the line at the rod's limit: the 2nd on the worn rod, the 3rd on steel", () => {
  const reel = { st: "reel", g: 0, fish: "f01", need: 2, hits: 0, miss: 0, period: 1600, w: 0.3, zone: 0.08, t0: 0 };
  // pos at 800ms = 1: outside the zone
  let r = F.press(reel, 800, { rod: 0, float: 0 }, seq(0));
  assert.deepEqual([r.s.st, r.s.miss, r.s.hits], ["reel", 1, 0]);
  near(r.s.period, 1600);
  r = F.press({ ...r.s, t0: 0 }, 800, { rod: 0, float: 0 }, seq(0));
  assert.deepEqual([r.s.st, r.s.msg, r.caught], ["over", "줄이 끊어졌습니다.", null]);
  r = F.press({ ...reel, miss: 1 }, 800, { rod: 2, float: 0 }, seq(0));
  assert.deepEqual([r.s.st, r.s.miss], ["reel", 2]);
});

test("the bait is used when the reel opens, only when it is on", () => {
  const s = { st: "bite", until: 9000 };
  assert.equal(F.press(s, 7000, { rod: 0, float: 0, bait: true }, seq(0.5, 0, 0)).bait, true);
  assert.equal(F.press(s, 7000, { rod: 0, float: 0, bait: false }, seq(0.5, 0, 0)).bait, false);
  // 0.5 is uncommon without bait (0.6 common), and uncommon still with it (0.47 common, 0.27 uncommon)
  assert.equal(F.press(s, 7000, { rod: 0, float: 0, bait: true }, seq(0.75, 0, 0)).s.g, 2);
  assert.equal(F.press(s, 7000, { rod: 0, float: 0, bait: false }, seq(0.75, 0, 0)).s.g, 1);
  // presses outside bite / reel / card do nothing
  const w = { st: "wait", at: 5 };
  assert.equal(F.press(w, 1, { rod: 0, float: 0 }, seq(0)).s, w);
});

test("pause stops everything; resume casts again", () => {
  const p = F.pause({ st: "reel", hits: 1 });
  assert.equal(p.st, "paused");
  assert.equal(F.step(p, 99999, { rod: 0, float: 0 }, Math.random), p);
  assert.equal(F.press(p, 1, { rod: 0, float: 0 }, seq(0)).s, p);
  assert.equal(F.cast(0, { rod: 0, float: 1 }, () => 0).at, 3000);
});

test("a landed fish goes to the stock and the dex; all twelve give one title, once", () => {
  let r = F.landed(empty(), "f01", "2026-12-25");
  assert.deepEqual([r.first, r.title], [true, null]);
  assert.deepEqual(F.readFish(r.eco), { rod: 0, float: 0, stock: { f01: 1 }, found: { f01: 1 }, caught: { f01: 1 }, since: { f01: "2026-12-25" }, total: 1, bait: 0, baitOn: false });
  r = F.landed(r.eco, "f01", "2026-12-26");
  // the fish log keeps how many were ever landed and the first day, whatever is spent later
  assert.deepEqual([F.readFish(r.eco).caught.f01, F.readFish(r.eco).since.f01], [2, "2026-12-25"]);
  assert.deepEqual([r.first, F.readFish(r.eco).stock.f01, F.readFish(r.eco).total], [false, 2, 2]);
  assert.equal(F.dexCount(r.eco), 1);
  let e = empty();
  for (const f of F.FISH.slice(0, 11)) e = F.landed(e, f.id).eco;
  r = F.landed(e, "f12");
  assert.equal(r.title, F.TITLE);
  assert.deepEqual(r.eco.loot.titles, [F.TITLE]);
  assert.equal(r.eco.gold, 0);                       // fish never pay gold
  assert.equal(F.landed(r.eco, "f12").title, null);
  assert.equal(F.landed(empty(), "nope").eco.fish, undefined);
});

test("counts by grade; using and getting bait", () => {
  let e = empty();
  for (const id of ["f01", "f01", "f05", "f06", "f10"]) e = F.landed(e, id).eco;
  assert.deepEqual(F.gradeCounts(e), [3, 1, 1, 0]);
  e = F.addBait(e, 3);
  assert.equal(F.readFish(e).bait, 3);
  e = F.setBaitOn(e, true);
  assert.equal(F.readFish(e).baitOn, true);
  e = F.useBait(e);
  assert.equal(F.readFish(e).bait, 2);
  e = F.useBait(F.useBait(e));
  assert.deepEqual([F.readFish(e).bait, F.readFish(e).baitOn], [0, false]);   // the last one turns it off
  assert.equal(F.readFish(F.useBait(e)).bait, 0);
});

test("gear is bought in order with gold and fish of one grade, from the biggest pile", () => {
  let e = { ...empty(), gold: 5000 };
  for (let i = 0; i < 7; i++) e = F.landed(e, "f01").eco;
  for (let i = 0; i < 2; i++) e = F.landed(e, "f02").eco;
  let r = F.buyGear(e, "rod");
  assert.equal(r.ok, false);
  assert.equal(r.msg, "흔함 물고기가 1마리 모자랍니다.");
  e = F.landed(e, "f02").eco;
  r = F.buyGear(e, "rod");
  assert.equal(r.ok, true);
  assert.equal(r.msg, "참나무 낚싯대를 샀습니다.");
  assert.deepEqual([r.eco.gold, F.readFish(r.eco).rod, F.readFish(r.eco).stock], [4500, 1, {}]);
  assert.equal(F.readFish(r.eco).found.f01, 1);       // the dex keeps what was spent
  assert.equal(F.readFish(r.eco).caught.f01, 7);
  assert.equal(F.buyGear({ ...e, gold: 499 }, "rod").msg, "골드가 1 G 모자랍니다.");
  // spends from the biggest pile first
  let f = { ...empty(), gold: 300 };
  for (let i = 0; i < 5; i++) f = F.landed(f, "f01").eco;
  for (let i = 0; i < 3; i++) f = F.landed(f, "f03").eco;
  r = F.buyGear(f, "float");
  assert.deepEqual([r.ok, F.readFish(r.eco).float, F.readFish(r.eco).stock], [true, 1, { f01: 1, f03: 1 }]);
  const top = { ...empty(), fish: { rod: 3, float: 3 } };
  assert.deepEqual([F.buyGear(top, "rod").ok, F.buyGear(top, "rod").msg], [false, "가장 좋은 낚싯대를 이미 갖고 있습니다."]);
  assert.equal(F.next(top, "float"), null);
  assert.equal(F.next(empty(), "rod").name, "참나무 낚싯대");
});
