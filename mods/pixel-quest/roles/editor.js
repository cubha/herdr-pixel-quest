// Pixel Quest editor tab: one file in a tab of its own (tab.new {mod, props:
// {role: "editor", file, on, line}}; the file panel and link.js open it).
// Edit and save (Ctrl+S), find in the file (Ctrl+Shift+F, F3 for the next), and Markdown opens as
// formatted text with a switch to its source. A file on another machine saves
// through that machine's shell; one too long to hold whole opens read-only.
// The logic is in ../editor.js.

import { div, svg } from "gpui-kit";
import { v_flex, h_flex, Editor, EditorState, InputState, Input, TextView } from "gpui-base";
import { readTextFile, writeTextFile, exec, theme, settings, checking, window } from "herdr";
import { P, unit, root, small, button } from "../kit.js";
import { langOf, isMarkdown, findAll, step, nearest, offsetOfLine, tabName, clip, saveCheck, chunks } from "../editor.js";

const ICON = (n) => `mods/pixel-quest/icons/${n}.svg`;
const SHOWN = 200; // matches painted in the Markdown view

export default class EditorTab {
  init(props, cx) {
    this.file = props.file ?? null; this.on = props.on ?? null; this.line = props.line ?? null;
    this.disk = null; this.code = null; this.cut = false; this.dirty = false; this.busy = false;
    this.error = this.file ? null : "열 파일이 없습니다"; this.note = null; this.stale = false;
    this.view = Boolean(this.file) && isMarkdown(this.file) && !this.line;
    this.matches = []; this.at = -1; this.query = "";
    this.handle = cx.focus_handle();
    this.find = InputState.new({ placeholder: "이 파일에서 찾기 (Ctrl+Shift+F)" });
    this.find.on("change", (_e, cx) => { this.query = this.find.value(); this.search(true); cx.notify(); });
    this.find.on("submit", (_e, cx) => { this.go(1); cx.notify(); });
    if (!this.file) return;
    this.load(cx);
    // Follows the disk while there is nothing unsaved here (an agent edits the same files).
    // Only while the window shows; a file on another machine is asked less often.
    if (!checking()) cx.timer.every(this.on ? 15000 : 4000, (cx) => { if (window()?.visible && !this.dirty && !this.busy && this.code) this.load(cx, true); });
  }

  close() { this.closed = true; this.code?.release(); this.code = null; this.find?.release(); }

  get readonly() { return this.cut; }
  text() { return this.code?.value() ?? ""; }

  // quiet: the background check; it only acts when the disk differs and nothing is unsaved.
  load(cx, quiet = false) {
    if (this.busy) return;
    this.busy = true;
    cx.spawn(async (cx) => {
      try {
        const raw = await readTextFile(this.file, { on: this.on });
        if (this.closed || (quiet && (this.dirty || raw === this.disk))) return;
        if (raw === null) { this.fail("이 파일은 더 이상 없습니다"); return; }
        if (raw.includes("\0")) { this.fail("바이너리 파일이라 열 수 없습니다"); return; }
        const { text, cut } = clip(raw);
        this.disk = raw; this.base = text; this.cut = cut; this.dirty = false; this.stale = false; this.error = null;
        if (this.code) this.code.set_value(text);
        else {
          const t = theme();
          this.code = EditorState.new({ language: langOf(this.file), readonly: this.readonly, line_numbers: true, value: text,
            font_family: settings().font_family, font_size: 13,
            syntax: { keyword: t.ansi5, string: t.ansi2, comment: t.dim, function: t.ansi4, type: t.ansi3, number: t.ansi1, constant: t.ansi6 } });
          this.code.on("change", (_e, cx) => {
            const dirty = this.text() !== this.base;
            if (this.query) this.search(false);
            if (dirty !== this.dirty || this.query) { this.dirty = dirty; if (dirty) this.note = null; cx.notify(); }
          });
          if (this.line) { const at = offsetOfLine(text, this.line); this.code.set_selected_range({ start: at, end: at }); }
        }
        this.note = quiet ? "디스크에서 바뀐 내용을 다시 읽었습니다" : this.cut ? "파일이 길어 앞부분만 읽기 전용으로 엽니다" : null;
        if (this.query) this.search(false);
      } catch { if (!quiet) this.fail("읽을 수 없는 파일입니다 (너무 큼·권한 없음)"); }
      finally { this.busy = false; cx.notify(); }
    });
  }

  fail(message) {
    // Keeps what is on screen if there are unsaved changes; else shows the reason alone.
    if (this.code && this.dirty) { this.note = message; return; }
    this.code?.release(); this.code = null; this.error = message;
  }

  // force: write over what is on disk now (after the user chose to), by taking it as the snapshot.
  save(cx, force = false) {
    if (!this.code) return;
    if (this.busy) { this.note = "파일을 읽는 중입니다. 잠시 뒤에 다시 저장하세요"; cx.notify(); return; }
    const text = this.text(), check = saveCheck({ text, disk: this.disk, on: this.on, cut: this.cut });
    if (!check.save) { this.note = check.why === "same" ? "바뀐 내용이 없습니다" : "앞부분만 연 파일은 저장할 수 없습니다"; cx.notify(); return; }
    this.busy = true;
    cx.spawn(async (cx) => {
      try {
        if (check.remote) await this.saveRemote(text, force ? null : check.expected);
        else await writeTextFile(this.file, text, force ? await readTextFile(this.file) : check.expected);
        this.disk = text; this.base = text; this.dirty = this.text() !== text; this.stale = false; this.note = "저장했습니다";
      } catch { this.stale = true; this.note = this.left ? `저장이 도중에 끊겼습니다. 전체 사본이 ${this.left}에 남아 있습니다` : "저장하지 못했습니다. 연 뒤에 디스크의 파일이 바뀌었거나 쓸 수 없는 파일입니다"; }
      finally { this.busy = false; cx.notify(); }
    });
  }

  // A file on another machine: writeTextFile is local only, so the text goes to that machine's
  // shell in pieces (one argument has a size limit) into a file beside the target, then over it
  // with cat, which keeps the target's mode and owner. expected null skips the changed-since check.
  async saveRemote(text, expected) {
    const same = async () => expected === null || (await readTextFile(this.file, { on: this.on })) === expected;
    if (!(await same())) throw new Error("stale");
    const tmp = `${this.file}.pq-save-${Date.now().toString(36)}`, sh = (script, ...args) => exec("sh", ["-c", script, "pq", ...args], { on: this.on, timeout: 60000 });
    const ok = (r) => { if (r.code !== 0) throw new Error(r.stderr || "write failed"); };
    this.left = null;
    try {
      ok(await sh('set -C; : > "$1"', tmp));               // -C: a file already there (a link too) stops the save
      for (const piece of chunks(text, 30000)) ok(await sh('printf %s "$2" >> "$1"', tmp, piece));
      if (!(await same())) throw new Error("stale");        // the pieces took a while: look once more
      this.left = tmp;                                       // a cat that breaks leaves the target cut short, so the whole copy stays
      ok(await sh('cat "$1" > "$2"', tmp, this.file));
      this.left = null;
    } finally { if (!this.left) await sh('rm -f "$1"', tmp).catch(() => null); }
  }

  // typed: the query changed, so start from the cursor; else keep the place.
  search(typed) {
    this.matches = findAll(this.text(), this.query);
    if (!this.matches.length) { this.at = -1; return; }
    if (typed || this.at >= this.matches.length || this.at < 0) this.at = nearest(this.matches, this.code?.selected_range().start ?? 0);
  }

  go(by) {
    if (!this.matches.length) return;
    this.at = step(this.at, this.matches.length, by);
    const m = this.matches[this.at];
    if (!this.view) this.code?.set_selected_range({ start: m.start, end: m.end });
  }

  // The code view keeps Ctrl+F to itself while it has the keyboard, so the chord that
  // always reaches here is Ctrl+Shift+F; plain Ctrl+F works from the Markdown view.
  key(e, cx) {
    if (e.key === "f3") { this.go(e.modifiers.shift ? -1 : 1); cx.notify(); return; }
    if (!(e.modifiers.control || e.modifiers.platform)) { if (e.key === "escape" && this.query) { this.find.set_value(""); this.code?.focus(); cx.notify(); } return; }
    if (e.key === "s") { this.save(cx); cx.stop_propagation(); }
    else if (e.key === "f") { this.code?.blur(); this.find.focus(); cx.stop_propagation(); cx.notify(); }
  }

  render(cx) {
    const u = unit(), md = Boolean(this.file) && isMarkdown(this.file), name = this.file ? tabName(this.file, this.dirty) : "파일";
    const dir = this.file ? this.file.split(/[\\/]/).slice(0, -1).join("/") : "";
    const count = this.query ? (this.matches.length ? `${this.at + 1}/${this.matches.length}` : "없음") : "";
    const head = h_flex().h(u(32)).flex_none().px(u(8)).gap(u(8)).items_center().bg(P.b1).border_b(u(2)).border_color(P.ink)
      .child(svg(ICON("file-text")).size(u(13)).flex_none().text_color(P.gt))
      .child(div().flex_none().text_color(this.dirty ? P.gt : P.onb).child(name))
      .child(div().flex_1().min_w(0).truncate().child(small(u, dir, P.onb)))
      .child(h_flex().w(u(220)).flex_none().h(u(24)).px(u(6)).gap(u(6)).items_center().bg(P.well).border(u(2)).border_color(P.b2)
        .child(svg(ICON("search")).size(u(12)).flex_none().text_color(P.gt2))
        .child(Input.new(this.find).flex_1().h_full().text_size(u(12)).text_color(P.text).bg(P.well).border_0())
        .when(Boolean(count), (el) => el.child(small(u, count, this.matches.length ? P.gt2 : P.dim))))
      .when(this.matches.length > 1, (el) => el
        .child(button(u, "ed-prev", svg(ICON("chevron-up")).size(u(11)).text_color(P.gt), (_e, cx) => { this.go(-1); cx.notify(); }, { pad: [1, 3], tooltip: "이전 찾은 곳 (Shift+F3)" }))
        .child(button(u, "ed-next", svg(ICON("chevron-down")).size(u(11)).text_color(P.gt), (_e, cx) => { this.go(1); cx.notify(); }, { pad: [1, 3], tooltip: "다음 찾은 곳 (Enter, F3)" })))
      .when(md, (el) => el.child(button(u, "ed-view", small(u, this.view ? "편집" : "보기", P.gt), (_e, cx) => { this.view = !this.view; cx.notify(); },
        { pad: [1, 6], tooltip: this.view ? "Markdown 원문을 고칩니다" : "서식을 입힌 모습으로 봅니다" })))
      .when(!this.readonly, (el) => el.child(button(u, "ed-save", small(u, "저장", this.dirty ? P.g4 : P.dim), (_e, cx) => this.save(cx),
        { pad: [1, 6], on: this.dirty, tooltip: "저장 (Ctrl+S)" })));
    const body = this.error ? div().flex_1().p(u(16)).child(small(u, this.error, P.muted))
      : !this.code ? div().flex_1().p(u(16)).child(small(u, "파일을 읽는 중…"))
      : this.view ? div().id("ed-md").flex_1().min_h(0).overflow_y_scrollbar().p(u(16)).font_family(settings().font_family).text_size(u(14)).line_height(`${u(22)}px`)
          .child(this.matches.slice(0, SHOWN).reduce((v, m, i) => v.highlight_range(m.start, m.end, i === this.at ? P.g1 : P.hover), TextView.markdown("ed-md-text", this.text()).selectable(true)))
      : div().flex_1().min_h(0).child(Editor.new(this.code).size_full());
    const foot = h_flex().h(u(22)).flex_none().px(u(8)).gap(u(8)).items_center().bg(P.chrome).border_t(u(2)).border_color(P.ink)
      .child(div().flex_1().min_w(0).truncate().child(small(u, this.note ?? (this.dirty ? "저장하지 않은 변경이 있습니다" : ""), this.stale ? P.warn : P.muted)))
      .when(this.stale, (el) => el
        .child(button(u, "ed-reload", small(u, "디스크 것으로 다시 읽기", P.gt), (_e, cx) => { this.dirty = false; this.load(cx); }, { pad: [0, 6], tooltip: "여기서 고친 내용을 버립니다" }))
        .child(button(u, "ed-force", small(u, "내 것으로 덮어쓰기", P.gt), (_e, cx) => this.save(cx, true), { pad: [0, 6], red: true, tooltip: "디스크에서 바뀐 내용을 버립니다" })));
    return root(u, v_flex().id("pq-editor").track_focus(this.handle).size_full().bg(P.wall)
      .on_key_down((e, cx) => this.key(e, cx))
      .child(head).child(body).child(foot));
  }
}
