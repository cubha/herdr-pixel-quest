// The editor tab's pure logic (mods/pixel-quest/editor.js). Run: node --test tests/
import test from "node:test";
import assert from "node:assert/strict";
import * as E from "../mods/pixel-quest/editor.js";

test("language: known extensions map, unknown ones pass through, no extension is plain text", () => {
  // Same names the file panel's preview gives the editor (its LANG table, else the extension).
  assert.equal(E.langOf("a/b.js"), "js");
  assert.equal(E.langOf("a/b.TSX"), "js");
  assert.equal(E.langOf("README.md"), "md");
  assert.equal(E.langOf("x.rs"), "rs");
  assert.equal(E.langOf("x.toml"), "yaml");
  assert.equal(E.langOf("Makefile"), "txt");
  assert.equal(E.langOf("dir.v2/Makefile"), "txt");
});

test("markdown files are told by extension, any case", () => {
  assert.deepEqual(["a.md", "A.MD", "x.markdown", "md", "a.mdx", "a.md.bak"].map(E.isMarkdown), [true, true, true, false, false, false]);
});

test("find: every match, case ignored, with its 1-based line; empty query finds nothing", () => {
  const text = "foo\nbar Foo\n\nfoofoo";
  assert.deepEqual(E.findAll(text, "foo"), [{ start: 0, end: 3, line: 1 }, { start: 8, end: 11, line: 2 }, { start: 13, end: 16, line: 4 }, { start: 16, end: 19, line: 4 }]);
  assert.deepEqual(E.findAll(text, ""), []);
  assert.deepEqual(E.findAll(text, "zzz"), []);
});

test("find: a query with regex characters is plain text, and matches are capped", () => {
  assert.equal(E.findAll("a.b a+b a.b", "a.b").length, 2);
  assert.equal(E.findAll("x".repeat(5000), "x").length, E.MAX_MATCHES);
});

test("step: next and previous wrap around, none stays -1", () => {
  assert.equal(E.step(0, 3, 1), 1);
  assert.equal(E.step(2, 3, 1), 0);
  assert.equal(E.step(0, 3, -1), 2);
  assert.equal(E.step(-1, 3, 1), 0);
  assert.equal(E.step(0, 0, 1), -1);
});

test("nearest: the first match at or after the cursor, else the first one", () => {
  const m = [{ start: 5 }, { start: 20 }, { start: 40 }];
  assert.equal(E.nearest(m, 0), 0);
  assert.equal(E.nearest(m, 20), 1);
  assert.equal(E.nearest(m, 21), 2);
  assert.equal(E.nearest(m, 99), 0);
  assert.equal(E.nearest([], 3), -1);
});

test("line to offset: 1-based, clamped to the text, CRLF counted as it is", () => {
  assert.equal(E.offsetOfLine("ab\ncd\nef", 1), 0);
  assert.equal(E.offsetOfLine("ab\ncd\nef", 2), 3);
  assert.equal(E.offsetOfLine("ab\ncd\nef", 3), 6);
  assert.equal(E.offsetOfLine("ab\ncd\nef", 9), 6);
  assert.equal(E.offsetOfLine("ab\r\ncd", 2), 4);
  assert.equal(E.offsetOfLine("ab", 0), 0);
});

test("tab name: the file's name, with a mark while it has unsaved changes", () => {
  assert.equal(E.tabName("/r/src/a.js", false), "a.js");
  assert.equal(E.tabName("C:\\r\\src\\a.js", true), "● a.js");
});

test("open command: a tab of this mod with the editor role, the file, its machine and line", () => {
  assert.deepEqual(E.openArgs("/r/src/a.js", { line: 12 }),
    { name: "a.js", mod: "pixel-quest", props: { role: "editor", file: "/r/src/a.js", on: null, line: 12 } });
  assert.deepEqual(E.openArgs("/r/a.md", { on: "box" }).props, { role: "editor", file: "/r/a.md", on: "box", line: null });
});

// Spec change (2026-12-21): the user's spaces live on the "wsl" machine, so a remote file must save too.
test("save check: unchanged text is not saved, else save against the snapshot, through the machine's shell when remote", () => {
  assert.deepEqual(E.saveCheck({ text: "a", disk: "a", on: null }), { save: false, why: "same" });
  assert.deepEqual(E.saveCheck({ text: "b", disk: "a", on: "box" }), { save: true, expected: "a", remote: true });
  assert.deepEqual(E.saveCheck({ text: "b", disk: "a", on: null }), { save: true, expected: "a", remote: false });
  assert.deepEqual(E.saveCheck({ text: "b", disk: "a", on: null, cut: true }), { save: false, why: "cut" });
});

test("too long to edit whole: past the limit the file opens cut and read-only", () => {
  assert.deepEqual(E.clip("abc", 10), { text: "abc", cut: false });
  assert.deepEqual(E.clip("abcdef", 3), { text: "abc", cut: true });
});

test("chunks: the text in pieces of at most n UTF-16 units, never splitting a surrogate pair, and joining back whole", () => {
  assert.deepEqual(E.chunks("abcdef", 4), ["abcd", "ef"]);
  assert.deepEqual(E.chunks("", 4), [""]);
  const t = "ab😀cd😀";
  const c = E.chunks(t, 3);
  assert.equal(c.join(""), t);
  assert.ok(c.every((x) => x.length <= 3 && !/[\uD800-\uDBFF]$/.test(x)));
});

test("remote link: the clicked text without its :line suffix, joined to the terminal's folder unless absolute", () => {
  assert.equal(E.remotePath("src/a.js:12:3", "/home/u/repo"), "/home/u/repo/src/a.js");
  assert.equal(E.remotePath("/etc/hosts", "/home/u"), "/etc/hosts");
  assert.equal(E.remotePath("./a.md", "/r/"), "/r/a.md");
  assert.equal(E.remotePath("a.md", null), null);
  assert.equal(E.remotePath("~/a.md", "/r"), null);
});
