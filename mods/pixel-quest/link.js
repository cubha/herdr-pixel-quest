// Ctrl/Cmd-click on a file path in a terminal: opens it in a Pixel Quest editor
// tab, at the line the path names (mod.json's link_handlers picks which files).
// A path Herdr could not resolve to this computer goes to the next handler.
import { run } from "herdr";
import { openArgs } from "./editor.js";

export function handleLink(click) {
  const { link, source } = click;
  if (link.kind !== "file" || !link.path || source.machine) return "pass";
  run("tab.new", openArgs(link.path, { line: link.line ?? null }));
  return "handled";
}
