// The editor tab's logic, with no Herdr imports so node can test it
// (tests/editor.test.mjs). The view is roles/editor.js.

// Extensions the code view knows under another name; the rest pass through.
export const LANG = { ts: "js", tsx: "js", mts: "js", cts: "js", jsx: "js", mjs: "js", toml: "yaml", jsonc: "json", svelte: "html", vue: "html", markdown: "md" };
export const MAX_MATCHES = 1000;
// readTextFile gives up to 1 MiB; past this the editor would crawl, so the file opens cut and read-only.
export const MAX_EDIT = 400000;

const base = (path) => String(path).split(/[\\/]/).pop() ?? "";
const ext = (path) => { const b = base(path), i = b.lastIndexOf("."); return i > 0 ? b.slice(i + 1).toLowerCase() : ""; };

export function langOf(path) {
  const e = ext(path);
  return e ? LANG[e] ?? e : "txt";
}

export const isMarkdown = (path) => ["md", "markdown"].includes(ext(path));

// Every match of the plain text q, case ignored: UTF-16 offsets and the 1-based line.
export function findAll(text, q) {
  const out = [];
  if (!q) return out;
  const hay = text.toLowerCase(), needle = q.toLowerCase();
  let line = 1, seen = 0;
  for (let i = hay.indexOf(needle); i !== -1 && out.length < MAX_MATCHES; i = hay.indexOf(needle, i + needle.length)) {
    for (; seen < i; seen++) if (text.charCodeAt(seen) === 10) line++;
    out.push({ start: i, end: i + needle.length, line });
  }
  return out;
}

// The match to go to from index i (-1: none yet), wrapping; -1 when there are none.
export const step = (i, n, by) => (n ? ((i < 0 ? (by > 0 ? 0 : n - 1) : i + by) % n + n) % n : -1);

// The first match at or after the cursor, else the first one.
export function nearest(matches, cursor) {
  if (!matches.length) return -1;
  const i = matches.findIndex((m) => m.start >= cursor);
  return i === -1 ? 0 : i;
}

// Where the 1-based line starts; past the end gives the last line's start.
export function offsetOfLine(text, line) {
  let at = 0;
  for (let n = 1; n < line; n++) {
    const next = text.indexOf("\n", at);
    if (next === -1) break;
    at = next + 1;
  }
  return at;
}

export const tabName = (path, dirty) => (dirty ? "● " : "") + base(path);

// The arguments of tab.new that open the file in an editor tab.
export const openArgs = (file, { on = null, line = null } = {}) =>
  ({ name: base(file), mod: "pixel-quest", props: { role: "editor", file, on, line } });

export const clip = (text, max = MAX_EDIT) => (text.length > max ? { text: text.slice(0, max), cut: true } : { text, cut: false });

// Whether to write, and against which snapshot. A local file goes through writeTextFile (it
// refuses if the disk no longer matches); a file on another machine goes through that machine's shell.
export function saveCheck({ text, disk, on, cut = false }) {
  if (cut) return { save: false, why: "cut" };
  if (text === disk) return { save: false, why: "same" };
  return { save: true, expected: disk, remote: Boolean(on) };
}

// The text in pieces of at most n UTF-16 units that never end inside a surrogate pair
// (a remote save sends each piece as one shell argument, and those have a size limit).
export function chunks(text, n) {
  const out = [];
  for (let i = 0; i < text.length;) {
    let end = Math.min(text.length, i + n);
    const c = text.charCodeAt(end - 1);
    if (end < text.length && c >= 0xd800 && c <= 0xdbff) end--;
    out.push(text.slice(i, end));
    i = end;
  }
  return out.length ? out : [""];
}

// A path clicked in a terminal on another machine: Herdr gives only the text. Without its
// :line[:column] suffix, joined to the terminal's folder unless absolute; null if it can't be told.
export function remotePath(raw, cwd) {
  const path = String(raw).replace(/:\d+(:\d+)?$/, "");
  if (path.startsWith("/")) return path;
  if (!cwd || path.startsWith("~")) return null;
  return `${cwd.replace(/\/+$/, "")}/${path.replace(/^\.\//, "")}`;
}
