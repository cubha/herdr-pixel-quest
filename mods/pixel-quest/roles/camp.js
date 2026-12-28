// "야영지": the camp, where the hero stays while the agents are out on their work (an
// expedition). The window opens on the camp itself (role camp, kit.js openCamp): the wide
// scene with the pet by the fire, and a name plate with an arrow on each place to go:
//   현상금 게시판  the notice board: three bounties a day, one a week, paid in light bait
//   지하 물가      fishing: wait -> bite (the float shakes, "!" over the hero) -> a zoomed
//                 window where the moving marker is stopped inside the green zone -> the card
//   던전 계단      locked for now (the mini dungeon comes later); the fire says the same
// 어종 도감 (the fish log) and 낚시 상점 (rods and floats for gold and fish) open from the
// bottom row. An agent waiting for input stops the fishing at once and the window says
// "원정대가 돌아왔습니다" with a button to go there. Space or Enter does what a click on
// the water does; 1 and 2 go to the board and the water from the camp.
// The rules live in fishing.js and bounty.js, the art's places in campart.js (generated).
// Copyright (c) 2026 cubha. MIT License.

import { div } from "gpui-kit";
import { h_flex, v_flex } from "gpui-base";
import { props, agents, panes, spaces, run, closeOverlay, shared, setShared } from "herdr";
import { P, unit, root, pic, frame, plaque, thin, small, button, cells, eco, setEco, hero, zoneNow } from "../kit.js";
import { fmt, josa, petStage, dayKey } from "../economy.js";
import { RANKS, zoneName } from "../gear.js";
import { agentNames, partyLines } from "../dialogs.js";
import * as F from "../fishing.js";
import * as B from "../bounty.js";
import { CAMP_ART as A } from "../campart.js";

// The scene in screen px (the art is 2 px a cell).
const W = A.scene[0] * 2, H = A.scene[1] * 2;
const NAME = { hub: "", water: "지하 물가", dex: "어종 도감", shop: "낚시 상점", board: "현상금 게시판" };
const WORD = { working: "일하는 중", blocked: "입력 필요", done: "끝남", idle: "쉬는 중" };
const COLOR = () => ({ working: P.working, blocked: P.blocked, done: P.done, idle: P.idle });
const BY = { 작업: "작업으로 채움", 낚시: "낚시로 채움" };
const CLEAR = "#00000000";
// The bounty board's paper and the ink on it (the same in every look).
const PAPER = "#d8c9a0", INK = "#2e1a1e";
// The bite mark sits right over the float: [float centre x, float top] in each line piece, in file px.
const FLOAT_AT = [[23, 96], [23, 86], [23, 96], [19, 86]];

export default class Camp {
  init(p, cx) {
    // Opened with no view: where it was last (the camp or the water).
    this.view = Object.hasOwn(NAME, p?.view) ? p.view : shared("pq.camp.at") === "water" ? "water" : "hub";
    this.from = this.view === "water" ? "water" : "hub";      // where the fish log and the shop go back to
    this.s = null;          // the catch in progress (fishing.js), at the water only
    this.card = null;       // the last catch: { first, title }
    this.hint = null;
    this.sel = null;        // the fish log's pick
    this.sig = "";
    this.handle = cx.focus_handle();
    if (this.view === "water") this.s = F.cast(Date.now(), this.ctx());
    // One clock for everything: the bite, the fish that flees, the marker, an agent that
    // starts to wait. Timers here cannot be stopped, so it runs for the window's life.
    cx.timer.every(33, (cx) => this.tick(cx));
    cx.timer.after(300, () => this.handle.focus());
  }

  close() { closeOverlay(props()?.overlay); }

  ctx() { const f = F.readFish(eco()); return { rod: f.rod, float: f.float, bait: f.baitOn }; }

  tick(cx) {
    const list = agents(), sig = list.map((a) => `${a.address}${a.status}`).join("|");
    let dirty = sig !== this.sig;
    this.sig = sig;
    if (this.view === "water" && this.s) {
      const now = Date.now(), blocked = list.some((a) => a.status === "blocked");
      let n = this.s;
      if (blocked) { if (n.st !== "paused") n = F.pause(); }
      else if (n.st === "paused") n = F.cast(now, this.ctx());
      else n = F.step(n, now, this.ctx());
      if (n !== this.s) { this.s = n; dirty = true; }
      if (n.st === "reel") dirty = true;   // the marker moves
    }
    if (dirty) cx.notify();
  }

  go(view, cx) {
    if (view === "water") { this.from = "water"; this.s = F.cast(Date.now(), this.ctx()); }
    else { this.s = null; if (view === "hub" || view === "board") this.from = "hub"; }
    this.view = view; this.hint = null; this.card = null;
    setShared("pq.camp.at", this.from);
    cx.notify();
  }

  // A click on the water, Space or Enter.
  pull(cx) {
    if (this.view !== "water" || !this.s) return;
    const r = F.press(this.s, Date.now(), this.ctx());
    if (r.s === this.s) return;
    if (r.bait) setEco(F.useBait(eco()));
    if (r.caught) {
      const now = new Date(), l = F.landed(eco(), r.caught, dayKey(now));
      setEco(B.onCatch(l.eco, F.fishOf(r.caught).g, now));
      this.card = { first: l.first, title: l.title };
    }
    this.s = r.s;
    cx.notify();
  }

  names() {
    const n = agentNames(agents(), panes(), spaces());
    return (a) => partyLines(a, n.detail(a)).name || "agent";
  }

  // ---- pieces ----
  // A bronze name plate with the key, an optional green badge, and an arrow that nods at the place.
  tag(u, id, left, top, label, o = {}) {
    const chip = (t) => div().flex_none().px(u(3)).bg(P.ink).border(u(1)).border_color(P.stone).child(small(u, t, o.off ? P.dim : P.text));
    const row = h_flex().h(u(16)).px(u(6)).gap(u(5)).items_center()
      .when(Boolean(o.key), (el) => el.child(chip(o.key)))
      .child(small(u, label, o.off ? P.dim : P.g3))
      .when(Boolean(o.badge), (el) => el.child(div().flex_none().px(u(3)).bg(P.done).child(small(u, o.badge, "#ffffff"))));
    const arrow = small(u, "▼", o.off ? P.dim : P.g3).absolute().left(0);
    return v_flex().id(id).absolute().left(u(left)).top(u(top)).items_start()
      .when(!o.off, (el) => el.cursor_pointer())
      .when(Boolean(o.tip), (el) => el.tooltip(o.tip))
      .on_mouse_down("left", (_e, cx) => cx.stop_propagation())
      .when(Boolean(o.go), (el) => el.on_click((_e, cx) => o.go(cx)))
      .child(thin(u, "bronze", row, { bg: o.off ? P.chrome : P.b1 }))
      .child(div().relative().h(u(12)).w(u(10)).ml(u(o.arrow ?? 12))
        .child(o.off ? arrow.top(0) : arrow.loop("top", { from: 0, to: u(3), period: 520 })));
  }

  // The place itself: a box that lights up under the pointer.
  spot(u, id, x, y, w, h, o = {}) {
    return div().id(id).absolute().left(u(x)).top(u(y)).w(u(w)).h(u(h)).border(u(2)).border_color(CLEAR)
      .when(Boolean(o.tip), (el) => el.tooltip(o.tip))
      .when(Boolean(o.go), (el) => el.cursor_pointer().hover((s) => s.border_color(P.g3).bg("#f6d87018"))
        .on_mouse_down("left", (_e, cx) => cx.stop_propagation())
        .on_click((_e, cx) => o.go(cx)));
  }

  // "원정": who is out, in the scene's top right corner.
  party(u) {
    const list = agents(), name = this.names(), col = COLOR();
    return v_flex().absolute().top(u(list.some((a) => a.status === "blocked") ? 32 : 8)).right(u(8)).w(u(168)).gap(u(3)).px(u(8)).py(u(6)).bg("#05060cc0").border(u(1)).border_color(P.stone)
      .child(small(u, "원정", P.g3))
      .when(list.length === 0, (el) => el.child(small(u, "함께하는 동료가 없습니다.", P.dim)))
      .children(list.slice(0, 5).map((a, i) => h_flex().id(`camp-ag-${i}`).gap(u(5)).items_center()
        .child(div().flex_none().size(u(6)).bg(col[a.status] ?? P.idle))
        .child(div().flex_1().min_w(0).truncate().child(small(u, `${name(a)} · ${WORD[a.status] ?? a.status}`, P.text)))))
      .when(list.length > 5, (el) => el.child(small(u, `그 밖에 ${list.length - 5}명`, P.dim)));
  }

  // ---- 야영지 (the first view) ----
  hub(u, h) {
    const e = eco();
    // The player's own hero by the fire: rank x sex, like the one at the water.
    const hk = `${h.sex}${RANKS.findIndex((r) => r.key === h.shown) + 1}`, hf = A.fire[hk] ? hk : "m1", fr = A.fire[hf];
    const own = e.pet ? e.pets[e.pet] : null, pk = e.pet ? `${e.pet}-${petStage(e.pet, own)}` : null, ps = pk ? A.pet[pk] : null;
    const ready = B.claimable(e, new Date());
    const board = (cx) => this.go("board", cx), water = (cx) => this.go("water", cx);
    return div().relative().w(u(W)).h(u(H)).overflow_hidden().bg(P.ink)
      .child(pic(u, "camp/hub2", W, H).absolute().top(0).left(0))
      .child(pic(u, `camp/fire-${hf}`, fr.size[0] * 2, fr.size[1] * 2).absolute().left(u(fr.at[0] * 2)).top(u(fr.at[1] * 2)))
      .when(Boolean(ps), (el) => el.child(pic(u, `camp/pet-${pk}`, ps[0] * 2, ps[1] * 2).absolute().left(u(A.petAt[0] * 2 - ps[0])).top(u((A.petAt[1] - ps[1]) * 2))))
      .child(this.spot(u, "camp-at-fire", 262, 190, 86, 76, { tip: "모닥불: 펫 돌보기는 다음 배포에서 열립니다." }))
      .child(this.spot(u, "camp-at-stairs", 16, 96, 80, 170, { tip: "던전 계단: 아직 잠겨 있습니다. 미니 던전은 뒤 배포에서 열립니다." }))
      .child(this.spot(u, "camp-at-board", 122, 148, 60, 56, { go: board }))
      .child(this.spot(u, "camp-at-water", 438, 222, 138, 84, { go: water }))
      .child(this.tag(u, "camp-tag-stairs", 12, 62, "던전 계단 · 잠김", { key: "3", off: true, tip: "미니 던전은 뒤 배포에서 열립니다." }))
      .child(this.tag(u, "camp-tag-board", 104, 112, "현상금 게시판", { key: "1", go: board, badge: ready ? `받기 ${ready}` : null, arrow: 42 }))
      .child(this.tag(u, "camp-tag-water", 438, 188, "지하 물가 · 낚시", { key: "2", go: water, arrow: 60 }))
      .child(this.party(u));
  }

  // ---- 지하 물가 ----
  water(u, h) {
    const f = F.readFish(eco()), s = this.s ?? { st: "paused" };
    const key = `${h.sex}${RANKS.findIndex((r) => r.key === h.shown) + 1}`, hr = A.hero[key] ?? A.hero.m1;
    // The better rods are drawn for one hero so far: the others keep their own rod.
    const rod = f.rod > 0 && A.rodUp.includes(key) ? `rod-${key}-${f.rod + 1}` : `rod-${key}`;
    const ln = A.line[f.float], dx = hr.tip[0] - A.lineTop[0], gap = A.lineTop[1] - (hr.tip[1] + 3);
    const at = (name, size, x, y) => pic(u, `camp/${name}`, size[0] * 2, size[1] * 2).absolute().left(u(x * 2)).top(u(y * 2));
    let line = at(`line-${f.float + 1}`, ln.size, ln.at[0] + dx, ln.at[1]);
    if (s.st === "bite") line = line.loop("left", { from: u((ln.at[0] + dx) * 2 - 2), to: u((ln.at[0] + dx) * 2 + 2), period: 180 });
    const said = s.st === "wait" ? "입질을 기다리는 중입니다. 찌가 떨리면 Space나 클릭으로 당기세요." : s.st === "bite" ? "찌가 떨립니다. 지금 당기세요!" : s.st === "over" ? s.msg : null;
    return div().id("camp-water").relative().w(u(W)).h(u(H)).overflow_hidden().bg(P.ink).cursor_pointer()
      .on_mouse_down("left", (_e, cx) => cx.stop_propagation())
      .on_click((_e, cx) => this.pull(cx))
      .child(pic(u, "camp/water", W, H).absolute().top(0).left(0))
      .child(at(`sit-${key}`, hr.size, hr.at[0], hr.at[1]))
      // The line was drawn from one hero's rod tip: it is carried up to this hero's.
      .when(gap > 0, (el) => el.child(div().absolute().left(u(hr.tip[0] * 2)).top(u((hr.tip[1] + 3) * 2)).w(u(2)).h(u(gap * 2)).bg(A.lineColor)))
      .child(line)
      .child(at(rod, hr.size, hr.at[0], hr.at[1]))
      .when(s.st === "bite", (el) => { const x = (ln.at[0] + dx) * 2 + FLOAT_AT[f.float][0] - 18; return el.child(div().absolute()
        .top(u(ln.at[1] * 2 + FLOAT_AT[f.float][1] - 57)).w(u(36)).h(u(54)).loop("left", { from: u(x - 2), to: u(x + 2), period: 180 })
        .child(pic(u, "camp/say-up", 36, 54).absolute().top(0).left(0))
        .child(pic(u, "bang-big", 4, 20).absolute().left(u(16)).top(u(14)).loop("opacity", { from: 0.4, to: 1, period: 500 }))); })
      .when(Boolean(said), (el) => el.child(h_flex().absolute().left(0).right(0).bottom(u(10)).justify_center()
        .child(div().px(u(8)).py(u(3)).bg("#05060cc0").border(u(1)).border_color(P.stone).child(small(u, said, s.st === "bite" ? P.g3 : P.text)))))
      .when(s.st === "reel" || s.st === "card", (el) => el.child(this.zoom(u, f, s)))
      .when(s.st === "paused", (el) => el.child(div().absolute().top(0).left(0).right(0).bottom(0).bg("#03040aa0").flex().items_center().justify_center()
        .child(div().text_color(P.text).child("잠시 멈춤"))));
  }

  // The zoomed window: the large float and the bar, then the card.
  zoom(u, f, s) {
    const ZW = A.zoom[0] * 2, ZH = A.zoom[1] * 2, BAR = 400;
    const pip = (c) => div().flex_none().size(u(8)).bg(c).border(u(1)).border_color(P.ink);
    const rodMiss = F.RODS[f.rod].miss;
    let body;
    if (s.st === "card") {
      const fish = F.fishOf(s.fish), g = F.GRADES[fish.g], sz = A.fish[fish.id];
      body = v_flex().w(u(ZW)).h(u(ZH)).items_center().justify_center().gap(u(6)).bg("#0a1020")
        .child(pic(u, `camp/${fish.id}`, sz[0] * 2, sz[1] * 2))
        .child(div().text_color(g.color).child(fish.name))
        .child(small(u, g.name, g.color))
        .child(small(u, fish.note, P.muted))
        .when(Boolean(this.card?.first), (el) => el.child(small(u, "어종 도감에 새로 올라갑니다.", P.g3)))
        .when(Boolean(this.card?.title), (el) => el.child(small(u, `열두 종을 모두 낚았습니다. 칭호 "${this.card.title}"를 얻었습니다.`, P.g3)))
        .child(small(u, "누르거나 Space를 누르면 다시 던집니다.", P.dim));
    } else {
      const p = F.pos(Date.now(), s.t0, s.period);
      body = v_flex().items_center().gap(u(8)).pb(u(8))
        .child(div().relative().w(u(ZW)).h(u(ZH)).overflow_hidden()
          .child(pic(u, "camp/zoom-bg", ZW, ZH).absolute().top(0).left(0))
          .child(pic(u, `camp/zoom-float-${f.float + 1}`, ZW, ZH).absolute().top(0).loop("left", { from: u(-2), to: u(2), period: 240 })))
        .child(div().relative().w(u(BAR)).h(u(14)).bg(P.ink).border(u(2)).border_color(P.stone)
          .child(div().absolute().top(0).bottom(0).left(u(s.zone * BAR)).w(u(s.w * BAR)).bg(P.done))
          .child(div().absolute().top(u(-3)).bottom(u(-3)).left(u(p * (BAR - 8))).w(u(4)).bg(P.g4).border(u(1)).border_color(P.ink)));
    }
    const head = h_flex().h(u(18)).px(u(6)).gap(u(6)).items_center().bg(P.b1)
      .child(small(u, s.st === "card" ? "낚았습니다!" : "물렸습니다! 초록 구간에서 멈추세요.", P.g3))
      .child(div().flex_1())
      .when(s.st === "reel", (el) => el
        .child(small(u, "맞힘", P.onb)).children(Array.from({ length: s.need }, (_, i) => pip(i < s.hits ? P.done : P.well)))
        .child(small(u, "실수", P.onb)).children(Array.from({ length: rodMiss }, (_, i) => pip(i < s.miss ? P.blocked : P.well))));
    return v_flex().id("camp-zoom").absolute().left(u((W - ZW - 4) / 2)).top(u(24)).bg(P.chrome).border(u(2)).border_color(P.b2).child(head).child(body);
  }

  // ---- 어종 도감 ----
  dex(u) {
    const f = F.readFish(eco());
    const say = (x) => (f.found[x.id]
      ? `${x.name}: ${x.note} 낚은 수 ${fmt(f.caught[x.id] ?? 0)} · 보유 ${fmt(f.stock[x.id] ?? 0)}${f.since[x.id] ? ` · 처음 낚은 날 ${f.since[x.id]}` : ""}`
      : `아직 낚지 못한 ${F.GRADES[x.g].name} 등급의 물고기입니다.`);
    const cell = (x) => {
      const got = Boolean(f.found[x.id]), sz = A.fish[x.id], g = F.GRADES[x.g], on = this.sel === x.id;
      return v_flex().id(`camp-dex-${x.id}`).w(u(136)).h(u(98)).flex_none().items_center().justify_center().cursor_pointer()
        .bg(P.chrome).border(u(2)).border_color(on ? P.g3 : P.ink).tooltip(say(x))
        .on_mouse_down("left", (_e, cx) => cx.stop_propagation())
        .on_click((_e, cx) => { this.sel = on ? null : x.id; this.hint = on ? null : say(x); cx.notify(); })
        .child(h_flex().h(u(70)).items_center().justify_center().child(got ? pic(u, `camp/${x.id}`, sz[0] * 2, sz[1] * 2) : div().text_size(u(24)).line_height(`${u(26)}px`).text_color(P.stone).child("?")))
        .child(small(u, got ? x.name : "???", got ? P.text : P.dim))
        .child(small(u, got ? `${g.name} · 낚은 수 ${fmt(f.caught[x.id] ?? 0)}` : g.name, g.color));
    };
    return h_flex().w(u(W)).h(u(H)).p(u(8)).gap(u(5)).flex_wrap().justify_center().items_start().bg(P.well).children(F.FISH.map(cell));
  }

  // ---- 낚시 상점 ----
  shop(u) {
    const e = eco(), f = F.readFish(e);
    const price = (it) => `${fmt(it.gold)} G + ${F.GRADES[it.fish.g].name} ${it.fish.n}마리`;
    const pct = (v) => `${Math.round(v * 100)}%`;
    const effect = { rod: (r) => `초록 구간 ${r.mul}배 · 실수 ${r.miss - 1}번`, float: (x) => `희귀 ${pct(x.odds[2])} · 전설 ${pct(x.odds[3])}` };
    const row = (kind, list, it, i, art, size) => {
      const have = i <= f[kind], nextUp = i === f[kind] + 1, using = i === f[kind];
      return h_flex().id(`camp-shop-${kind}-${i}`).h(u(70)).flex_none().gap(u(8)).px(u(6)).items_center().bg(P.chrome).border(u(2)).border_color(using ? P.b3 : P.ink)
        .child(div().flex_none().w(u(66)).flex().justify_center().child(pic(u, `camp/${art}-${i + 1}`, size[0] * 2, size[1] * 2).when(!have, (x) => x.opacity(0.45))))
        .child(v_flex().flex_1().min_w(0).gap(u(2))
          .child(div().truncate().text_color(using ? P.g3 : have ? P.text : P.muted).child(it.name))
          .child(small(u, effect[kind](it), P.muted))
          .child(small(u, using ? "쓰는 중" : have ? "보유" : nextUp ? price(it) : `${list[i - 1].name} 다음에 살 수 있습니다`, using ? P.done : P.dim)))
        .when(nextUp, (el) => el.child(button(u, `camp-buy-${kind}`, small(u, "사기", P.g3), (_ev, cx) => {
          const r = F.buyGear(eco(), kind);
          if (r.ok) setEco(r.eco);
          this.hint = r.msg; cx.notify();
        }, { on: true, pad: [1, 8] })));
    };
    const col = (title, kind, list, art, size) => v_flex().w(u(276)).gap(u(4))
      .child(small(u, title, P.g3))
      .children(list.map((it, i) => row(kind, list, it, i, art, Array.isArray(size[0]) ? size[i] : size)));
    return h_flex().w(u(W)).h(u(H)).p(u(8)).gap(u(8)).items_start().bg(P.well)
      .child(col("낚싯대", "rod", F.RODS, "gear-rod", A.gearRod))
      .child(col("찌", "float", F.FLOATS, "gear-float", A.gearFloat));
  }

  // ---- 현상금 게시판 ----
  board(u) {
    const now = new Date(), list = B.list(eco(), now);
    const row = (b) => h_flex().id(`camp-bounty-${b.id}`).h(u(46)).flex_none().gap(u(10)).px(u(8)).items_center().bg(b.got ? "#8f8468" : PAPER).border(u(2)).border_color(b.done && !b.got ? P.done : P.ink)
      .child(v_flex().flex_1().min_w(0).gap(u(3))
        .child(div().text_color(INK).child(b.text))
        .child(h_flex().gap(u(8)).items_center()
          .child(small(u, `${BY[b.by]} · ${b.have}/${b.need}`, "#5a3418"))
          .child(cells(u, { pct: (b.have / b.need) * 100, tone: b.done ? P.done : P.g2 }, 10, 4, 8))))
      .child(small(u, `빛 미끼 ${b.bait}개`, INK))
      .child(b.got ? div().w(u(48)).flex().justify_center().child(small(u, "받음", INK))
        : !b.done ? div().w(u(48)).flex().justify_center().child(small(u, "진행 중", "#5a3418"))
        : button(u, `camp-claim-${b.id}`, small(u, "받기", P.g3), (_ev, cx) => {
          const r = B.claim(eco(), b.id, new Date());
          if (r.ok) setEco(r.eco);
          this.hint = r.msg; cx.notify();
        }, { on: true, pad: [1, 8], w: 48 }));
    return v_flex().w(u(W)).h(u(H)).p(u(10)).gap(u(6)).bg(P.well)
      .child(small(u, "오늘의 현상금", P.g3))
      .children(list.filter((b) => !b.weekly).map(row))
      .child(div().h(u(4)))
      .child(small(u, "이번 주 현상금", P.g3))
      .children(list.filter((b) => b.weekly).map(row))
      .child(div().flex_1())
      .child(small(u, "보상은 빛 미끼입니다. 물가에서 켜고 던지면 그 한 번은 희귀·전설 확률이 2배가 됩니다.", P.muted));
  }

  render() {
    const u = unit();
    const e = eco(), h = hero(), f = F.readFish(e), counts = F.gradeCounts(e), v = this.view;
    const list = agents(), waiting = list.find((a) => a.status === "blocked"), name = this.names();
    const out = list.filter((a) => a.status === "working").map(name);
    const atWater = v === "water" || ((v === "dex" || v === "shop") && this.from === "water");
    const link = (id, label, on, go) => button(u, id, small(u, label, on ? P.g3 : P.text), go, { on, pad: [1, 8] });
    const toggle = (k) => (_ev, cx) => this.go(v === k ? this.from : k, cx);
    const crumb = h_flex().flex_none().h(u(18)).gap(u(6)).items_center()
      .child(div().id("camp-home").flex_none().cursor_pointer().text_color(v === "hub" ? P.g3 : P.gt2).hover((s) => s.text_color(P.g3))
        .on_mouse_down("left", (_ev, cx) => cx.stop_propagation())
        .on_click((_ev, cx) => this.go("hub", cx)).child("야영지"))
      .when(v !== "hub", (el) => el.child(small(u, `▸ ${NAME[v]}`, P.text)))
      .child(div().flex_1())
      .child(div().min_w(0).truncate().child(this.hint ? small(u, this.hint, P.done)
        : small(u, out.length ? `원정 중: ${out.slice(0, 3).join(", ")}${out.length > 3 ? ` 외 ${out.length - 3}명` : ""}` : "원정 중인 동료가 없습니다.", P.muted)));
    const scene = v === "water" ? this.water(u, h) : v === "dex" ? this.dex(u) : v === "shop" ? this.shop(u) : v === "board" ? this.board(u) : this.hub(u, h);
    // An agent waits for input: the red line over the scene's top, with the way there.
    const back = waiting ? h_flex().id("camp-back").absolute().top(0).left(0).right(0).h(u(24)).px(u(8)).gap(u(8)).items_center().bg("#8a1a1a")
      .child(div().flex_1().min_w(0).truncate().child(small(u, `원정대가 돌아왔습니다. ${josa(name(waiting), "이/가")} 입력을 기다립니다.`, "#fff4e0")))
      .child(button(u, "camp-go", small(u, `${name(waiting)}에게 가기`, P.text), () => { run("pane.focus", { pane: waiting.pane }); this.close(); }, { pad: [1, 8] })) : null;
    const foot = h_flex().flex_none().h(u(24)).gap(u(8)).items_center()
      .child(h_flex().id("camp-fish").gap(u(4)).items_center().tooltip("가진 물고기: 흔함 · 드묾 · 희귀 · 전설")
        .child(small(u, "물고기", P.muted))
        .children(counts.flatMap((n, g) => [g ? small(u, "·", P.dim) : null, small(u, fmt(n), F.GRADES[g].color)].filter(Boolean))))
      .child(small(u, `빛 미끼 ${fmt(f.bait)}개`, P.muted))
      .when(atWater, (el) => el
        .child(small(u, `${F.RODS[f.rod].name} · ${F.FLOATS[f.float].name}`, P.muted))
        .child(link("camp-bait", f.baitOn ? "빛 미끼 쓰는 중" : "빛 미끼 쓰기", f.baitOn, (_ev, cx) => {
          if (!f.bait) this.hint = "빛 미끼가 없습니다. 현상금 게시판에서 받을 수 있습니다.";
          else { setEco(F.setBaitOn(eco(), !f.baitOn)); this.hint = null; }
          cx.notify();
        })))
      .child(div().flex_1())
      .when(atWater, (el) => el.child(link("camp-open-shop", "낚시 상점", v === "shop", toggle("shop"))))
      .child(link("camp-open-dex", `도감 ${F.dexCount(e)}/${F.FISH.length}`, v === "dex", toggle("dex")));
    const body = v_flex().size_full().gap(u(6)).items_center()
      .child(div().w(u(W)).child(plaque(u, `야영지 · ${zoneName(zoneNow())}`, button(u, "camp-close", small(u, "닫기", P.text), () => this.close(), { pad: [1, 8] }))))
      .child(div().w(u(W)).child(crumb))
      .child(div().relative().w(u(W)).h(u(H)).flex_none().border(u(0)).child(scene).when(Boolean(back), (el) => el.child(back)))
      .child(div().w(u(W)).child(foot));
    return root(u, div().id("camp").size_full().track_focus(this.handle)
      .on_mouse_down("left", (_ev, cx) => cx.stop_propagation())
      .on_key_down((ev, cx) => {
        const k = ev.key;
        if (k === "space" || k === " " || k === "enter") { if (v === "water") { this.pull(cx); cx.stop_propagation(); } }
        else if (v === "hub" && (k === "1" || k === "2")) { this.go(k === "1" ? "board" : "water", cx); cx.stop_propagation(); }
      })
      .child(frame(u, "gold", body, { pad: [8, 10], floor: true, web: "br", tiles: 3 }).size_full()));
  }
}
