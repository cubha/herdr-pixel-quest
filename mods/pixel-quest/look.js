// Pixel Quest's time of day and seasons: which tablet and decoration the work area
// shows, and the layout file that shows them. No Herdr imports, so
// tests/look.test.mjs runs it under node. The art comes from art-src/gen_look.py.
//
// The work area has two backgrounds on one box: `main-wrap` (the stone tablet,
// lit for the time of day) and `main` inside it (a see-through decoration for the
// season: moss, snow, vines...). Both fill the same box, so they crop alike; the
// decoration is drawn for five shapes of box so its corners stay in view.
// Copyright (c) 2026 cubha. MIT License.

const ART = "mods/pixel-quest/art";
const LOOK = `${ART}/look`;

/** dawn 5-7, day 7-17, dusk 17-21, night 21-5. */
export function phaseOf(h) {
  if (h >= 5 && h < 7) return "dawn";
  if (h >= 7 && h < 17) return "day";
  if (h >= 17 && h < 21) return "dusk";
  return "night";
}

/** Month (1-12) -> winter | spring | summer | autumn | halloween | xmas. */
export function seasonOf(m) {
  if (m === 12) return "xmas";
  if (m === 10) return "halloween";
  if (m <= 2) return "winter";
  if (m <= 5) return "spring";
  if (m <= 8) return "summer";
  return "autumn";
}

/** Width / height x 100 of the decoration art: the box shapes it is drawn for. */
export const BUCKETS = [85, 115, 136, 170, 210];
const USUAL = 136;

/** The bucket nearest to a box's shape. */
export function bucketOf(w, h) {
  if (!(w > 0) || !(h > 0)) return USUAL;
  const r = Math.log(w / h);
  return BUCKETS.reduce((best, b) => (Math.abs(Math.log(b / 100) - r) < Math.abs(Math.log(best / 100) - r) ? b : best), USUAL);
}

/** Whether the look must be written again before the minute's tick: the window has just become
 *  active (an inactive one keeps the file's shape, kit.js applyLook), or the last write failed. */
export const lookDue = (active, wasActive, failed) => Boolean(failed || (active && !wasActive));

// The work column holds the tab bar (42), the season's ledge (8) and the status block (44:
// the spacer under the work body 8, the sill 8 and the bar 28, drawn by the status role so
// the pet's marks can stand above its head); the work body pads 8 at the sides and between
// its children.
const BARS = 42 + 8 + 8 + 8 + 28, PAD = 8;

/** The work area's size from the window (vw, vh), the work column's width and the side panel. */
export function mainArea({ vh, workW, panel }) {
  const w = workW - PAD * 2 - (panel?.open ? panel.w + PAD : 0);
  return { w, h: vh - BARS };
}

// The season (snow caps, petals, leaves) lies on the work area's top edge, as the mockup
// has it: an 8px row of its own over the work body, where the body's top padding was.
const LEDGE = { id: "ledge", type: "block", content: { mod: "pixel-quest", props: { role: "ledge" } }, size: { px: 8 } };
const UNDER = { id: "ledge-under", type: "column", size: { px: 8 }, children: [] };

// The hero's panel on top of the sidebar's lists (roles/hero.js): open, or folded to its band.
export const HERO_PX = { open: 318, shut: 28 };
const HERO = { id: "hero", type: "block", content: { mod: "pixel-quest", props: { role: "hero" } }, size: { px: HERO_PX.open } };

const find = (n, id) => (n && typeof n === "object" ? (n.id === id ? n : (n.children ?? []).map((c) => find(c, id)).find(Boolean)) : null);

/** The side panel: shown and how wide, a click (layouts/.state) over the file. */
export function panelState(file, state) {
  const p = find(file, "panel") ?? {};
  const c = state?.nodes?.panel ?? {};
  const hidden = c.hidden ?? p.hidden ?? false;
  return { open: !hidden, w: Number(c.size?.px ?? p.size?.px) || 368 };
}

/** The sidebar's width: a click (layouts/.state) over the file. */
export function sidebarW(file, state) {
  return Number(state?.nodes?.sidebar?.size?.px ?? find(file, "sidebar")?.size?.px) || 268;
}
/** The hero panel's state from shared pq.hero: "open" (true / unset), "big" ("big": the
 *  portrait alone, as wide as the panel) or "shut" (false, or "big-shut": folded from big). */
export const heroMode = (v) => (v === false || v === "big-shut" ? "shut" : v === "big" ? "big" : "open");
/** The band's zoom icon: open <-> big. */
export const heroToggleBig = (v) => (heroMode(v) === "big" ? true : "big");
/** The band's fold icon: folds, and unfolds back to the state it was folded from. */
export const heroToggleFold = (v) => (v === "big" ? "big-shut" : v === "big-shut" ? "big" : v === false ? true : false);
/** The big panel for a sidebar width: the portrait at the largest whole multiple of 120 x 131
 *  that fits the panel's inside (1x to 3x: whole px per cell keep the dots sharp, since Herdr
 *  stretches images smoothly), and the block's height, fitted to that portrait (never under
 *  the open panel's, so 2x keeps the lists below where they were). Inside = width - root 8 -
 *  panel border 4 - padding 4 - portrait frame 6; height = portrait + root 8 + band 20 +
 *  gap 6 + border 4 + padding 4 + frame 6 + 2 to spare. Under 2x (k 1) there is no big view:
 *  the panel shows as open (heroPx, roles/hero.js). */
export function heroBig(sideW) {
  const room = Math.max(0, Math.min(360, (Number(sideW) || 0) - 22));
  const k = Math.max(1, Math.min(3, Math.floor(room / 120)));
  return { w: 120 * k, h: 131 * k, k, px: Math.max(131 * k + 50, HERO_PX.open) };
}
/** Whether the sidebar is wide enough for the big view (2x or more). */
export const canBig = (sideW) => heroBig(sideW).k >= 2;
/** The hero panel's height: by its state (pq.hero), folded while the sidebar is down to its rail. */
export function heroPx(v, sideW) {
  const mode = heroMode(v);
  if (sideW < 160 || mode === "shut") return HERO_PX.shut;
  return mode === "big" && canBig(sideW) ? heroBig(sideW).px : HERO_PX.open;
}

/** The sanctum of stars (themes astral1..astral5) is a night sky outside the clock: no
 *  time of day, whatever the settings say. The season still hangs its things over the scene. */
export const timeless = (theme) => /^astral[1-5]$/.test(String(theme));

/** The art for a look: { tablet, deco, wall } (wall: the light layout's outer wall or the
 *  sanctum's outer night, else null). */
export function lookArt({ theme, phase, season, bucket }) {
  // The sanctum: the whole scene is the decoration (one per stage, season and box shape), the tablet a plain night.
  // Named sanctum<n>, not astral<n>: Herdr caches a picture by its path, so a redrawn scene needs a new name to show without a restart.
  if (timeless(theme)) return { tablet: `${LOOK}/tablet-astral-none.png`, deco: `${LOOK}/deco-${theme.replace("astral", "sanctum")}-${season}-${bucket}.png`, wall: `${ART}/zone/${theme}/bg-work.png` };
  const light = theme === "light";
  const dim = light && phase !== "day" && phase !== "none";
  return {
    tablet: `${LOOK}/tablet-${theme}-${phase}.png`,
    deco: `${LOOK}/deco-${theme}-${season}-${bucket}.png`,
    wall: light ? (dim ? `${LOOK}/bg-slate-${phase}.png` : `${ART}/bg-slate.png`) : null,
  };
}

/** The seasons the settings window can pin (pq.season); anything else = by the calendar. */
export const PINNED = ["spring", "summer", "autumn", "winter"];

/** What shows now: { phase, season } (each "none" while switched off). season: a pinned
 *  one of PINNED, else the calendar's (with Halloween and Christmas). */
export function lookNow(d, { time = true, seasons = true, season = null } = {}) {
  const s = PINNED.includes(season) ? season : seasonOf(d.getMonth() + 1);
  return { phase: time ? phaseOf(d.getHours()) : "none", season: seasons ? s : "none" };
}

/**
 * The layout file's text with the look in it, or null when it isn't a Pixel Quest
 * layout. o: { art, fontSize?, panelColor?, heroPx? (the hero panel's height), focus? (the
 * focused pane's border: the sanctum's gold by stage) }. Moves an older file to the two-layer
 * shape (main inside main-wrap, the party drawer on main-wrap). Everything else stays
 * as written, the panel's hidden flag included (layout.set would drop it).
 * Returns the same text when nothing changes.
 */
export function layoutWith(text, { art, fontSize, panelColor, heroPx, focus } = {}) {
  let root;
  try { root = JSON.parse(text); } catch { return null; }
  const body = find(root, "work-body");
  if (!body || !Array.isArray(body.children)) return null;
  let wrap = find(root, "main-wrap");
  if (!wrap) {
    const i = body.children.findIndex((c) => c.id === "main");
    if (i < 0) return null;
    const main = body.children[i];
    wrap = { id: "main-wrap", type: "column", children: [main] };
    body.children[i] = wrap;
  }
  if (body.floating) { wrap.floating = body.floating; delete body.floating; }
  const work = find(root, "work");
  if (work && Array.isArray(work.children) && !find(root, "ledge")) {
    const at = work.children.indexOf(body);
    if (at >= 0) {
      work.children.splice(at, 1, { ...LEDGE }, body, { ...UNDER, children: [] });
      if (typeof body.padding === "number") body.padding = [0, body.padding];
    }
  }
  // The spacer and the sill go into the status block, which draws them itself (same height).
  const bar = find(root, "status");
  if (work && Array.isArray(work.children) && bar && bar.size?.px === 28) {
    work.children = work.children.filter((c) => c.id !== "ledge-under" && c.id !== "sill");
    bar.size = { px: 44 };
  }
  // The hero's panel: an older file gets the block, every file the height asked for.
  const lists = find(root, "sidebar-lists");
  if (lists && Array.isArray(lists.children)) {
    let hero = find(lists, "hero");
    // (Herdr's script engine has no structuredClone)
    if (!hero) { hero = JSON.parse(JSON.stringify(HERO)); lists.children.unshift(hero); }
    if (heroPx) hero.size = { px: heroPx };
  }
  const main = find(wrap, "main");
  if (!main) return null;
  wrap.background = { image: art.tablet, fit: "cover" };
  main.background = { image: art.deco, fit: "cover" };
  if (art.wall) root.background = { image: art.wall, fit: "cover" };
  if (focus && main.content?.pane?.focus) main.content.pane.focus.color = focus;
  root.terminal_opacity = 0;
  // Notifications (Herdr's own and every notify()) in the theme, unless the file names another mod.
  if (root.toast == null) root.toast = "pixel-quest";
  if (fontSize) root.font_size = fontSize;
  const panel = find(root, "panel");
  if (panel && panelColor) panel.background = panelColor;
  const out = JSON.stringify(root, null, 2) + "\n";
  // Same look as before: hand back the very text, so nothing gets written.
  try { if (JSON.stringify(JSON.parse(text)) === JSON.stringify(root)) return text; } catch { /* written below */ }
  return out;
}

// Light look out of daylight: walls, floors and panels dim, a little blue at night.
const DIM = { dawn: [0.84, 0.81, 0.88], dusk: [0.86, 0.78, 0.76], night: [0.64, 0.68, 0.84] };

/** A surface color as the time of day shows it (light look only). */
export function dim(hex, theme, phase) {
  const f = theme === "light" ? DIM[phase] : null;
  if (!f) return hex;
  const h = hex.replace("#", "");
  return "#" + [0, 2, 4].map((i, k) => Math.round(parseInt(h.slice(i, i + 2), 16) * f[k]).toString(16).padStart(2, "0")).join("");
}
