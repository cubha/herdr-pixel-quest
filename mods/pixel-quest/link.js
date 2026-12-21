// Ctrl/Cmd-click on a file path in a terminal: opens it in a Pixel Quest editor
// tab, at the line the path names (mod.json's link_handlers picks which files).
// For a terminal on another machine Herdr gives only the clicked text, so the
// path is worked out from the terminal's folder and opened if that file exists.
// Anything else goes to the next handler.
import { run, readTextFile } from "herdr";
import { openArgs, remotePath } from "./editor.js";

export async function handleLink(click) {
  const { link, source } = click;
  if (link.kind !== "file") return "pass";
  const on = source.machine ?? null, line = link.line ?? null;
  const path = on ? remotePath(link.raw, source.cwd) : link.path;
  if (!path) return "pass";
  if (on && (await readTextFile(path, { on }).catch(() => null)) === null) return "pass";
  run("tab.new", openArgs(path, { on, line }));
  return "handled";
}
