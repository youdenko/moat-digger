"""Moat Digger results page: one full-width HTML page for all assessed ideas.

moat_digger.py prepares the data and calls render(); the page replaces COMPARISON.md.
Sections: key figures, ranking, dig effort (one small chart per live idea), moats, threats, details.
Colours follow the dataviz reference palette: one blue for data, a blue ramp for moat strength,
the fixed status colours (always with an icon and a word) for gates and threats.
"""
import html
import math
import urllib.parse

# The Moat Digger logo: a castle, the digger arm built into it, and the moat. Used in the board header
# (linked to the castle animation) and, through moat_digger.write_page, on the animation page itself.
LOGO_INNER = (
    '<path fill="currentColor" fill-rule="evenodd" d="M3 25V9.5h3v2.5h2.2V9.5h3v2.5h2.2V9.5h3v2.5h2.2V9.5h3V25Z '
    'M9.6 25v-4.2a2 2 0 0 1 4 0V25Z M10.8 14.4h1.6v2.8h-1.6Z"/>'
    '<g class="arm"><path d="M18.4 11.4L24.4 4.6L28.6 20.6" fill="none" stroke="#f5a700" stroke-width="2.4" '
    'stroke-linecap="round" stroke-linejoin="round"/><circle cx="18.4" cy="11.4" r="1.9" fill="#f5a700"/>'
    '<path d="M26.2 19.6H31V22Q31 25 28 25Q26.6 25 26.2 23.6Z" fill="#f5a700"/></g>'
    '<path d="M0 26.6q2-1.5 4 0t4 0t4 0t4 0t4 0t4 0t4 0t4 0V32H0Z" fill="#257de0"/>')


def logo_svg(size):
    return '<svg viewBox="0 0 32 32" width="%d" height="%d" aria-hidden="true">%s</svg>' % (size, size, LOGO_INNER)


FAVICON = 'data:image/svg+xml,' + urllib.parse.quote(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><style>.c{fill:#191919}'
    '@media (prefers-color-scheme: dark){.c{fill:#efefef}}</style>'
    + LOGO_INNER.replace('fill="currentColor"', 'class="c"') + '</svg>')

LOGO_CSS = """
.logo { display: inline-flex; color: inherit; border-radius: 8px; }
.logo:focus-visible { outline: 2px solid var(--series-1); outline-offset: 3px; }
.logo .arm { transform-box: view-box; transform-origin: 18.4px 11.4px; }
.logo:hover .arm, .logo:focus-visible .arm { animation: logo-dig 1.1s ease-in-out infinite; }
@keyframes logo-dig { 50% { transform: rotate(-14deg); } }
@media (prefers-reduced-motion: reduce) { .logo:hover .arm, .logo:focus-visible .arm { animation: none; } }
"""

CSS = """
.viz-root {
  color-scheme: light;
  --page: #f9f9f9; --surface-1: #ffffff; --text-primary: #191919; --text-secondary: #666666;
  --grid: #e7e7e7; --axis: #c2c2c2; --series-1: #257de0; --range: rgba(37,125,224,0.18);
  --ring: rgba(11,11,11,0.10);
  --s1: #cce3fd; --s2: #b6d5f8; --s3: #9dc8f7; --s4: #84b9f3; --s5: #6aabf1; --s6: #519ced;
  --s7: #257de0; --s8: #2370cd; --s9: #1757ac; --s10: #0e3d7e; --ink-low: #0b0b0b; --ink-high: #ffffff;
}
@media (prefers-color-scheme: dark) {
  :root:where(:not([data-theme="light"])) .viz-root {
    color-scheme: dark;
    --page: #0b0b0b; --surface-1: #191919; --text-primary: #efefef; --text-secondary: #9c9c9c;
    --grid: #303030; --axis: #474747; --series-1: #338ced; --range: rgba(51,140,237,0.22);
    --ring: rgba(255,255,255,0.10);
    --s1: #0e3d7e; --s2: #0f4a96; --s3: #1757ac; --s4: #1b64be; --s5: #2370cd; --s6: #257de0;
    --s7: #338ced; --s8: #6aabf1; --s9: #9dc8f7; --s10: #cce3fd; --ink-low: #ffffff; --ink-high: #0b0b0b;
  }
}
:root[data-theme="dark"] .viz-root {
  color-scheme: dark;
  --page: #0b0b0b; --surface-1: #191919; --text-primary: #efefef; --text-secondary: #9c9c9c;
  --grid: #303030; --axis: #474747; --series-1: #338ced; --range: rgba(51,140,237,0.22);
  --ring: rgba(255,255,255,0.10);
  --s1: #0e3d7e; --s2: #0f4a96; --s3: #1757ac; --s4: #1b64be; --s5: #2370cd; --s6: #257de0;
  --s7: #338ced; --s8: #6aabf1; --s9: #9dc8f7; --s10: #cce3fd; --ink-low: #ffffff; --ink-high: #0b0b0b;
}
html, body { margin: 0; }
.viz-root { background: var(--page); color: var(--text-primary); min-height: 100vh; box-sizing: border-box;
  font: 14px/1.45 system-ui, -apple-system, "Segoe UI", sans-serif; padding: 28px 32px 40px; }
.viz-root *, .viz-root *::before, .viz-root *::after { box-sizing: border-box; }
header h1 { font-size: 24px; font-weight: 600; margin: 0; display: flex; align-items: center; gap: 10px; }
header p { color: var(--text-secondary); margin: 4px 0 0; max-width: 980px; }
h2 { font-size: 17px; font-weight: 600; margin: 34px 0 4px; }
.lead { color: var(--text-secondary); margin: 0 0 12px; max-width: 980px; }
.card { background: var(--surface-1); border: 1px solid var(--ring); border-radius: 10px; }
.tiles { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 14px; margin-top: 20px; }
.tile { padding: 14px 16px; }
.tile .label { color: var(--text-secondary); font-size: 13px; }
.tile .value { font-size: 30px; font-weight: 600; line-height: 1.2; margin-top: 2px; }
.tile .note { color: var(--text-secondary); font-size: 12.5px; }
.rank { padding: 4px 18px 8px; }
.rank .row { display: grid; align-items: center; gap: 18px; padding: 12px 0; border-top: 1px solid var(--grid);
  grid-template-columns: minmax(170px, 1.1fr) 70px minmax(330px, 3fr) minmax(300px, 1.7fr) minmax(200px, 0.9fr); }
.rank .row.head { border-top: 0; padding: 8px 0 2px; color: var(--text-secondary); font-size: 12px; }
.rank .row.muted { opacity: 0.62; }
.name { font-weight: 600; font-size: 15px; }
.name small { display: block; color: var(--text-secondary); font-weight: 400; font-size: 12px; }
.big { font-size: 30px; font-weight: 600; text-align: right; line-height: 1; }
.big small { display: block; font-size: 11px; font-weight: 400; color: var(--text-secondary); margin-top: 4px; }
.strip svg { width: 100%; height: auto; display: block; }
.strip .nums { color: var(--text-secondary); font-size: 12px; margin-top: 2px; }
.chips { display: flex; flex-wrap: wrap; gap: 6px; }
.chip { display: inline-flex; align-items: center; gap: 6px; border: 1px solid var(--ring); border-radius: 999px;
  padding: 2px 9px 2px 3px; font-size: 12px; white-space: nowrap; background: var(--surface-1); }
.chip i, .tcell i { width: 17px; height: 17px; border-radius: 50%; display: inline-grid; place-items: center;
  font-style: normal; font-size: 11px; font-weight: 700; color: #ffffff; flex: none; }
.good i { background: #0aac23; } .warning i { background: #fbb315; color: #0b0b0b; }
.serious i { background: #f18a59; } .critical i { background: #dc3c3d; }
.neutral i { background: var(--axis); color: var(--text-primary); }
.verdict { color: var(--text-secondary); font-size: 12.5px; margin-top: 6px; }
.effort { font-size: 13px; }
.effort b { font-size: 16px; font-weight: 600; }
.effort span { display: block; color: var(--text-secondary); font-size: 12px; }
.legend { display: flex; flex-wrap: wrap; gap: 18px; color: var(--text-secondary); font-size: 12px; margin: 0 0 10px; }
.legend span { display: inline-flex; align-items: center; gap: 6px; }
.legend svg { width: 26px; height: 14px; }
.panels { display: grid; grid-template-columns: repeat(auto-fit, minmax(340px, 1fr)); gap: 14px; }
.panel details summary { color: var(--text-secondary); cursor: pointer; font-size: 12.5px; margin-top: 6px; }
.matrix table { table-layout: fixed; }
.matrix thead th:first-child { width: 170px; }
.panel { padding: 14px 14px 10px; max-width: 640px; }
.panel h3 { font-size: 15px; font-weight: 600; margin: 0; }
.panel .stat { color: var(--text-secondary); margin: 2px 0 4px; font-size: 13px; }
.panel .stat b { color: var(--text-primary); font-weight: 600; }
.panel svg { width: 100%; height: auto; display: block; overflow: visible; }
.gridline { stroke: var(--grid); stroke-width: 1; }
.base, .band { stroke: var(--axis); stroke-width: 1; }
.tick, .note { fill: var(--text-secondary); font-size: 10.5px; font-variant-numeric: tabular-nums; }
.tiername { fill: var(--text-secondary); font-size: 11px; }
.steplabel { fill: var(--text-secondary); font-size: 10.5px; font-weight: 600; }
.endlabel { fill: var(--text-primary); font-size: 12px; font-weight: 600; }
.line { fill: none; stroke: var(--series-1); stroke-width: 2; stroke-linejoin: round; stroke-linecap: round; }
.dot { fill: var(--series-1); stroke: var(--surface-1); stroke-width: 2; }
.hollow { fill: var(--surface-1); stroke: var(--series-1); stroke-width: 2; }
.hollow2 { fill: var(--surface-1); stroke: var(--text-secondary); stroke-width: 2; }
.claim { fill: var(--text-secondary); }
.rangebar { fill: var(--range); }
.dugbar { fill: var(--series-1); }
.greenwash { fill: rgba(10,172,35,0.16); }
.redwash { fill: rgba(220,60,61,0.14); }
.effort .chip { display: inline-flex; margin-top: 6px; white-space: normal; color: var(--text-primary); font-size: 12px; }
.hit { fill: transparent; outline: none; }
[data-tip] { cursor: default; }
.matrix { overflow-x: auto; padding: 6px 14px 10px; }
.matrix table { border-collapse: separate; border-spacing: 3px; width: 100%; }
.matrix th { font-size: 11.5px; font-weight: 500; color: var(--text-secondary); text-align: center; padding: 4px 2px; }
.matrix th.rowh { text-align: left; color: var(--text-primary); font-size: 13px; font-weight: 600; overflow-wrap: break-word; padding-right: 10px; }
.matrix th small { display: block; font-size: 10.5px; }
.mcell { text-align: center; border-radius: 6px; padding: 7px 4px; font-size: 13px; font-weight: 600;
  font-variant-numeric: tabular-nums; min-width: 58px; color: var(--ink-low); }
.mcell small { font-weight: 500; font-size: 11.5px; }
.m0 { background: transparent; color: var(--text-secondary); box-shadow: inset 0 0 0 1px var(--grid); font-weight: 500; }
.m1 { background: var(--s1); } .m2 { background: var(--s2); } .m3 { background: var(--s3); }
.m4 { background: var(--s4); } .m5 { background: var(--s5); } .m6 { background: var(--s6); }
.m7 { background: var(--s7); color: var(--ink-high); } .m8 { background: var(--s8); color: var(--ink-high); }
.m9 { background: var(--s9); color: var(--ink-high); } .m10 { background: var(--s10); color: var(--ink-high); }
.scale { display: flex; align-items: center; gap: 3px; font-size: 11.5px; color: var(--text-secondary); margin: 0 0 8px; flex-wrap: wrap; }
.scale .sw { width: 22px; height: 14px; border-radius: 3px; }
.tcell { text-align: center; font-size: 12.5px; padding: 6px 4px; border-radius: 6px; box-shadow: inset 0 0 0 1px var(--grid);
  white-space: nowrap; min-width: 52px; }
.tcell i { width: 15px; height: 15px; font-size: 10px; vertical-align: -3px; margin-right: 3px; }
.tcell.zero { color: var(--text-secondary); }
details.idea { margin-top: 10px; }
details.idea > summary { list-style: none; cursor: pointer; padding: 12px 16px; display: flex; gap: 14px; align-items: baseline; }
details.idea > summary::-webkit-details-marker { display: none; }
details.idea > summary::before { content: "+"; color: var(--text-secondary); width: 12px; font-weight: 600; }
details.idea[open] > summary::before { content: "-"; }
details.idea > summary .v { color: var(--text-secondary); font-size: 13px; }
.dbody { padding: 0 16px 16px 42px; }
.facts { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 10px 24px; margin-bottom: 12px; }
.facts div { font-size: 13px; }
.facts b { display: block; font-size: 12px; color: var(--text-secondary); font-weight: 500; }
table.digs { border-collapse: collapse; width: 100%; font-size: 12.5px; }
table.digs th, table.digs td { text-align: left; padding: 6px 10px 6px 0; border-bottom: 1px solid var(--grid); vertical-align: top; }
table.digs th { color: var(--text-secondary); font-weight: 500; font-size: 12px; }
table.digs td.n, table.digs th.n { text-align: right; font-variant-numeric: tabular-nums; }
.small { color: var(--text-secondary); font-size: 12.5px; margin: 8px 0 0; }
details.explain { margin-top: 34px; }
details.explain .dbody { padding: 0 16px 16px; }
.gloss { display: grid; grid-template-columns: repeat(auto-fit, minmax(420px, 1fr)); gap: 14px; }
.gloss .card { padding: 12px 16px 14px; }
.gloss h3 { font-size: 14px; font-weight: 600; margin: 2px 0 10px; }
.gloss dl { margin: 0; display: grid; grid-template-columns: 40px 1fr; gap: 7px 10px; font-size: 13px; }
.gloss dl.terms { grid-template-columns: 130px 1fr; }
.gloss dt { font-weight: 600; color: var(--text-secondary); font-variant-numeric: tabular-nums; }
.gloss dd { margin: 0; }
.gloss dd b { font-weight: 600; }
.gloss .deep { display: block; color: var(--text-secondary); font-size: 12px; }
a { color: var(--series-1); }
footer { color: var(--text-secondary); font-size: 12.5px; margin-top: 34px; max-width: 1100px; }
#tip { position: fixed; display: none; pointer-events: none; z-index: 10; max-width: 360px;
  background: var(--surface-1); color: var(--text-primary); border: 1px solid var(--ring);
  box-shadow: 0 6px 18px rgba(0,0,0,0.16); border-radius: 7px; padding: 8px 10px; font-size: 12.5px; }
#tip .t1 { font-weight: 600; margin-bottom: 2px; }
#tip div + div { color: var(--text-secondary); }
@media (max-width: 1180px) {
  .rank .row { grid-template-columns: minmax(150px, 1fr) 60px minmax(260px, 2.4fr); }
  .rank .row > .gates, .rank .row > .effort { grid-column: 1 / -1; }
  .rank .row.head > .gates, .rank .row.head > .effort { display: none; }
}
"""

JS = """
(function () {
  var tip = document.getElementById('tip');
  function move(x, y) {
    var r = tip.getBoundingClientRect(), px = x + 14, py = y + 14;
    if (px + r.width > window.innerWidth - 8) px = x - r.width - 14;
    if (py + r.height > window.innerHeight - 8) py = y - r.height - 14;
    tip.style.left = Math.max(8, px) + 'px';
    tip.style.top = Math.max(8, py) + 'px';
  }
  function show(el, x, y) {
    tip.textContent = '';
    el.getAttribute('data-tip').split('\\n').forEach(function (line, i) {
      var d = document.createElement('div');
      d.textContent = line;
      if (i === 0) d.className = 't1';
      tip.appendChild(d);
    });
    tip.style.display = 'block';
    move(x, y);
  }
  document.querySelectorAll('[data-tip]').forEach(function (el) {
    if (!el.hasAttribute('tabindex')) el.setAttribute('tabindex', '0');
    el.addEventListener('mouseenter', function (e) { show(el, e.clientX, e.clientY); });
    el.addEventListener('mousemove', function (e) { move(e.clientX, e.clientY); });
    el.addEventListener('mouseleave', function () { tip.style.display = 'none'; });
    el.addEventListener('focus', function () { var b = el.getBoundingClientRect(); show(el, b.right, b.top); });
    el.addEventListener('blur', function () { tip.style.display = 'none'; });
  });
})();
"""

ICON = {"good": "✓", "warning": "!", "serious": "!", "critical": "✕", "neutral": "?"}

# Plain meaning of every code, shown in the glossary and as header tooltips.
# Wording follows references/rubric.md.
MEANING = {
    "M1": ("Outside professionals (accountants, consultants, agencies) recommend the product and keep their "
           "clients on it, or the name is trusted enough that buyers pay more.",
           "They require it, or the brand lifts the price."),
    "M2": ("The product holds the official record of the customer's work. Leaving means losing history and "
           "breaking what depends on it.",
           "It is the daily backbone: if it stops, the business stops."),
    "M3": ("The product does the work itself (sends, books, pays, orders), not only shows figures or gives advice.",
           "It acts on its own, without a person clicking to approve."),
    "M4": ("Customers use the output without checking it, like payroll or tax figures.",
           "High-stakes numbers that people trust blindly."),
    "M5": ("The company holds a licence or approval that a newcomer must wait months or years for. Serving "
           "regulated customers does not count.",
           "A hard licence of 6-24 months or more, held by the company itself."),
    "M6": ("Many people or companies must use the same product together, so one cannot leave alone.",
           "A whole market, league or ecosystem would have to move at once."),
    "M7": ("Every customer's real use makes the product better for all customers, and what it learns stays "
           "with the company, not the customer.",
           "Real results improve a shared model that a rival cannot buy or copy."),
    "M8": ("Keeping it running takes constant, dull work (connections, deliveries, payouts) that customers and "
           "rivals do not want to carry.",
           "Relentless operations nobody else wants to take on."),
    "M9": ("A business model that the big existing player will not copy, because copying it would hurt its own "
           "income.",
           "A named rival would lose money by copying it."),
    "M10": ("Exclusive access a rival cannot get on the same terms: a contract, a dataset, a patent, a key person.",
            "Exclusive and lasting."),
    "M11": ("A way of working that delivers changes clearly faster, cheaper or with fewer errors than rivals, "
            "measured, and hard to copy even when a rival can see it. Building fast with AI alone does not count: "
            "everyone has that.",
            "Years of built-up routines, tools and know-how that rivals cannot match quickly (Toyota)."),
    "V1": ("The customer rebuilds the few features it really uses with AI coding tools.", None),
    "V2": ("A rival copies or matches the product within about 3 months.", None),
    "V3": ("A free open-source tool does the job, and AI makes it easy to install and run.", None),
    "V4": ("The bigger system the product plugs into (an accounting package, a booking app, Microsoft) adds "
           "the feature for free. At 2 the score is capped at 60.", None),
    "V5": ("An agency builds the bigger customers their own version for less than they pay the product.", None),
    "V6": ("The next ChatGPT, Claude or Gemini release does the core job directly.", None),
    "V7": ("AI shrinks the customers' whole industry, so they can no longer pay. At 2 it is a kill switch: "
           "the score is capped at 20.", None),
    "V8": ("The price is per user, and AI cuts the number of users.", None),
    "V9": ("The work the product supports stops existing. At 2 it is a kill switch: the score is capped at 20.",
           None),
    "V10": ("AI agents replace the people who use the screens.", None),
    "V11": ("A licence, privacy or fee rule could bring fines or an order to stop. At 2 the score is capped "
            "at 40.", None),
}


def esc(text):
    return html.escape("" if text is None else str(text), quote=True)


def num(x):
    return "-" if x is None else str(x)


def eur(hours, rate):
    return "EUR {:,}".format(int(round(hours * rate)))


def count_of(n, word):
    return "%d %s%s" % (n, word, "" if n == 1 else "s")


def chip(kind, text, tip=None):
    t = ' data-tip="%s"' % esc(tip) if tip else ""
    return '<span class="chip %s"%s><i aria-hidden="true">%s</i>%s</span>' % (kind, t, ICON[kind], esc(text))


def demand_chip(idea):
    lvl = idea["demand"]
    if lvl is None:
        return chip("neutral", "Demand not assessed")
    kind = "critical" if lvl <= 2 else ("warning" if lvl == 3 else "good")
    return chip(kind, "Demand %d of 5" % lvl, "Demand evidence %d: %s\n%s" % (lvl, idea["demand_text"], idea["demand_note"]))


def econ_chip(idea):
    st = idea["economics"]
    if st is None:
        return chip("neutral", "Economics not assessed")
    kind = {"pass": "good", "watch": "warning", "fail": "critical", "fail (plan)": "serious"}.get(st, "neutral")
    return chip(kind, "Economics " + st, "Economics: %s\n%s" % (st, idea["economics_note"]))


def legal_chip(idea):
    lv = idea["legal"]
    if lv is None:
        return chip("neutral", "Legal not assessed")
    kind, word = {0: ("good", "clear"), 1: ("warning", "grey zone"), 2: ("critical", "blocked")}[lv]
    return chip(kind, "Legal " + word, "Legal exposure V11 = %d (%s)" % (lv, word))


# ---------- ranking strip ----------

SX0, SX1 = 10, 590


def sx(v):
    return SX0 + (SX1 - SX0) * max(0, min(100, v)) / 100.0


def strip_axis(tiers):
    out = []
    lo = 0
    for top, name in tiers:
        out.append('<text class="tiername" x="%.1f" y="12" text-anchor="middle">%s</text>' % (sx((lo + top) / 2.0), esc(name)))
        lo = top
    for v in (0, 20, 40, 60, 80, 100):
        out.append('<text class="tick" x="%.1f" y="28" text-anchor="middle">%d</text>' % (sx(v), v))
    return '<svg viewBox="0 0 600 32" aria-hidden="true">%s</svg>' % "".join(out)


def strip(idea):
    t, b, c, s = idea["today"] or 0, idea["backed"], idea["claimed"], idea["stretch"]
    head = b if b is not None else (c if c is not None else t)
    y = 22
    out = ['<line class="base" x1="%.1f" x2="%.1f" y1="%d" y2="%d"/>' % (sx(0), sx(100), y, y)]
    for v in (20, 40, 60, 80):
        out.append('<line class="band" x1="%.1f" x2="%.1f" y1="%d" y2="%d"/>' % (sx(v), sx(v), y - 6, y + 6))
    if s is not None and s > t:
        out.append('<rect class="rangebar" x="%.1f" y="%d" width="%.1f" height="8" rx="4"/>' % (sx(t), y - 4, sx(s) - sx(t)))
    if head > t:
        out.append('<rect class="dugbar" x="%.1f" y="%d" width="%.1f" height="8" rx="4"/>' % (sx(t), y - 4, sx(head) - sx(t)))
    if c is not None and b is not None and c != b:
        out.append('<rect class="claim" x="%.1f" y="%d" width="2" height="20" rx="1"/>' % (sx(c) - 1, y - 10))
    if s is not None:
        out.append('<circle class="hollow2" cx="%.1f" cy="%d" r="4"/>' % (sx(s), y))
    out.append('<circle class="hollow" cx="%.1f" cy="%d" r="5"/>' % (sx(t), y))
    out.append('<circle class="dot" cx="%.1f" cy="%d" r="7.5"/>' % (sx(head), y))
    tip = "%s\nToday %s, Reachable backed by digs %s, claimed %s, Stretch %s" % (
        idea["name"], num(idea["today"]), num(b), num(c), num(s))
    svg = '<svg viewBox="0 0 600 44" role="img" aria-label="%s" data-tip="%s">%s</svg>' % (
        esc(tip.replace("\n", ": ")), esc(tip), "".join(out))
    nums = "Today %s &rarr; backed <b>%s</b>%s &middot; stretch %s" % (
        num(idea["today"]), num(b), "" if c is None or c == b else " (claimed %d)" % c, num(s))
    return '<div class="strip">%s<div class="nums">%s</div></div>' % (svg, nums)


def legend():
    def key(svg_body, text):
        return '<span><svg viewBox="0 0 26 14" aria-hidden="true">%s</svg>%s</span>' % (svg_body, text)
    return '<div class="legend">%s%s%s%s%s</div>' % (
        key('<circle class="dot" cx="13" cy="7" r="5.5"/>', "Reachable backed by a dig plan (12-24 months)"),
        key('<circle class="hollow" cx="13" cy="7" r="4.5"/>', "Today"),
        key('<rect class="dugbar" x="1" y="3" width="24" height="8" rx="4"/>', "Distance the digs cover"),
        key('<rect class="claim" x="12" y="0" width="2" height="14" rx="1"/>', "Reachable as first claimed"),
        key('<rect class="rangebar" x="1" y="3" width="17" height="8" rx="4"/><circle class="hollow2" cx="21" cy="7" r="3.5"/>',
            "Stretch: everything goes right"))


def ranking(ideas, tiers, rate, horizon):
    rows = ['<div class="row head"><div>Idea</div><div class="big" style="font-size:12px;font-weight:400">Backed</div>'
            '<div>%s</div><div class="gates">Gates (these decide before the score)</div>'
            '<div class="effort">Digging and money</div></div>' % strip_axis(tiers)]
    for i in ideas:
        status = "" if i["live"] else ' <small>%s</small>' % esc(i["status"])
        stale = " (stale)" if i["stale"] else ""
        name = '<div class="name">%s%s<small>assessed %s%s</small></div>' % (esc(i["name"]), status, esc(i["assessed"]), stale)
        big = '<div class="big">%s<small>%s</small></div>' % (num(i["backed"] if i["backed"] is not None else i["claimed"]),
                                                             "of 100" if i["backed"] is not None else "claimed")
        gates = '<div class="gates"><div class="chips">%s%s%s</div><div class="verdict">%s</div></div>' % (
            demand_chip(i), econ_chip(i), legal_chip(i), esc(i["verdict"]))
        money = money_chip(i, horizon) if i["live"] else ""
        if i["digs"] and i["unestimated"] == len(i["digs"]):
            effort = '<div class="effort"><span>%s, hours not estimated</span>%s</div>' % (count_of(len(i["digs"]), "dig"), money)
        elif i["hours"] is not None and i["digs"]:
            effort = '<div class="effort"><b>%d h</b><span>%s &middot; %s</span>%s%s</div>' % (
                i["hours"], eur(i["hours"], rate), count_of(len(i["digs"]), "dig"),
                "<span>%d not estimated</span>" % i["unestimated"] if i["unestimated"] else "", money)
        else:
            effort = '<div class="effort"><span>no dig plan</span>%s</div>' % money
        rows.append('<div class="row%s">%s%s%s%s%s</div>' % ("" if i["live"] or i.get("benchmark") else " muted",
                                                              name, big, strip(i), gates, effort))
    return '<div class="card rank">%s</div>' % "".join(rows)


# ---------- dig effort small multiples ----------

W, H = 520, 214
ML, MR, MT, MB = 34, 46, 22, 36


def nice_step(top, target_ticks=5):
    raw = top / float(target_ticks)
    mag = 10 ** math.floor(math.log10(raw)) if raw > 0 else 1
    for m in (1, 2, 2.5, 5, 10):
        if raw <= m * mag:
            return max(1, int(m * mag))
    return int(10 * mag)


def point_tip(p, rate):
    lines = ["Step %d: %s" % (p["step"], "; ".join(p["labels"]))]
    hours = "%d h" % p["hours"] if p["estimated"] else "hours not estimated"
    lines.append("%s for this step; %d h in all (%s)" % (hours, p["cum_hours"], eur(p["cum_hours"], rate)))
    score = "Score after this step: %d" % p["score"]
    if p["raw"] < 0:
        score += " (formula gives %.1f; scores stop at 0)" % p["raw"]
    lines.append(score)
    if p.get("months") is not None:
        lines.append("First proof in about %s months: %s" % (p["months"], p["first_proof"]))
    lines.append("When: %s. Confidence it works: %s" % (p["when"], p["confidence"]))
    return "\n".join(lines)


def panel(idea, xmax, xstep, ymax, rate):
    pts = idea["points"]
    pw, ph = W - ML - MR, H - MT - MB

    def X(h):
        return ML + pw * min(h, xmax) / float(xmax)

    def Y(s):
        return MT + ph * (1 - min(s, ymax) / float(ymax))

    out = []
    for v in range(0, ymax + 1, 10):
        cls = "base" if v == 0 else ("band" if v == 20 else "gridline")
        out.append('<line class="%s" x1="%.1f" x2="%.1f" y1="%.1f" y2="%.1f"/>' % (cls, ML, ML + pw, Y(v), Y(v)))
        out.append('<text class="tick" x="%.1f" y="%.1f" text-anchor="end" dy="0.32em">%d</text>' % (ML - 6, Y(v), v))
    if ymax >= 20:
        out.append('<text class="note" x="%.1f" y="%.1f" text-anchor="end">lowest band ends at 20</text>' % (ML + pw, Y(20) - 5))
    for v in range(0, xmax + 1, xstep):
        out.append('<text class="tick" x="%.1f" y="%.1f" text-anchor="middle">%d</text>' % (X(v), Y(0) + 15, v))
    out.append('<text class="note" x="%.1f" y="%.1f" text-anchor="middle">estimated hours of work, added up</text>'
               % (ML + pw / 2.0, Y(0) + 31))
    out.append('<text class="note" x="%.1f" y="%.1f">score</text>' % (ML - 30, MT - 10))
    d = "M%.1f,%.1f" % (X(0), Y(pts[0]["score"]))
    for p in pts[1:]:
        d += " H%.1f V%.1f" % (X(p["cum_hours"]), Y(p["score"]))
    out.append('<path class="line" d="%s"/>' % d)
    out.append('<circle class="hollow" cx="%.1f" cy="%.1f" r="4"/>' % (X(0), Y(pts[0]["score"])))
    start = "Today: score %d" % pts[0]["score"]
    if pts[0]["raw"] < 0:
        start += "\nFormula gives %.1f; scores stop at 0" % pts[0]["raw"]
    out.append('<circle class="hit" cx="%.1f" cy="%.1f" r="12" data-tip="%s"/>' % (X(0), Y(pts[0]["score"]), esc(start)))
    for p in pts[1:]:
        x, y = X(p["cum_hours"]), Y(p["score"])
        out.append('<circle class="dot" cx="%.1f" cy="%.1f" r="4.5"/>' % (x, y))
        out.append('<text class="steplabel" x="%.1f" y="%.1f" text-anchor="middle">%d</text>' % (x, y - 9, p["step"]))
        out.append('<circle class="hit" cx="%.1f" cy="%.1f" r="12" data-tip="%s"/>' % (x, y, esc(point_tip(p, rate))))
    last = pts[-1]
    out.append('<text class="endlabel" x="%.1f" y="%.1f" dy="0.32em">%d</text>' % (X(last["cum_hours"]) + 10, Y(last["score"]), last["score"]))
    label = "%s: score %d today, %d after %d estimated hours of digging" % (idea["name"], pts[0]["score"], last["score"], last["cum_hours"])
    svg = '<svg viewBox="0 0 %d %d" role="img" aria-label="%s">%s</svg>' % (W, H, esc(label), "".join(out))
    stat = "Today <b>%d</b> &rarr; <b>%d</b> after the dig plan. <b>%d h</b>, %s." % (
        pts[0]["score"], last["score"], last["cum_hours"], eur(last["cum_hours"], rate))
    if idea["unestimated"]:
        stat += " %d dig(s) without hours." % idea["unestimated"]
    steps = "".join("<li><b>%d</b> %s</li>" % (p["step"], esc("; ".join(p["labels"]))) for p in pts[1:])
    return ('<section class="card panel"><h3>%s</h3><p class="stat">%s</p>%s'
            '<ol class="small" style="list-style:none;padding:0">%s</ol></section>' % (
                esc(idea["name"]), stat, svg, steps))


def effort_section(ideas, rate):
    live = [i for i in ideas if i["live"] and i["points"]]
    if not live:
        return "<p class=\"lead\">No live idea has a dig plan yet.</p>"
    top_hours = max(i["points"][-1]["cum_hours"] for i in live)
    top_score = max(p["score"] for i in live for p in i["points"])
    xstep = nice_step(max(top_hours, 10))
    xmax = int(math.ceil(max(top_hours, 10) / float(xstep)) * xstep)
    ymax = max(30, int(math.ceil((top_score + 5) / 10.0) * 10))
    return '<div class="panels">%s</div>' % "".join(panel(i, xmax, xstep, ymax, rate) for i in live)


# ---------- money: revenue against the hours put in ----------

def kfmt(v):
    if abs(v) >= 1000:
        return "%s%dK" % ("-" if v < 0 else "", int(round(abs(v) / 1000.0)))
    return "%d" % int(round(v))


def money_chip(idea, horizon):
    c = idea["cash"]
    if not c:
        return chip("neutral", "No revenue estimate")
    be = c["breakeven"]
    if be == 0:
        return chip("good", "Never below zero")
    if be is None:
        return chip("critical", "No break-even in %d months" % horizon)
    return chip("good" if be <= 24 else "warning", "Break-even month %d" % be)


def assumptions(rv, rate):
    parts = []
    if rv.get("price_once"):
        parts.append("EUR {:,} per new customer".format(rv["price_once"]))
    if rv.get("price_month"):
        parts.append("EUR {:,} per customer a month".format(rv["price_month"]))
    parts.append("first sale in month %d, then %s a month" % (rv["first_sale_month"], ("%.2f" % rv["new_per_month"]).rstrip("0").rstrip(".")))
    if rv.get("churn_month"):
        parts.append("%d%% lost a month" % round(rv["churn_month"] * 100))
    parts.append("%d%% left after direct costs" % round(rv["margin"] * 100))
    if rv.get("hours_per_sale"):
        parts.append("%s h to deliver each sale" % rv["hours_per_sale"])
    if rv.get("run_hours_month"):
        parts.append("%s h a month to sell and run" % rv["run_hours_month"])
    parts.append("digs at %s h a month" % rv.get("pace_hours_month", 30))
    return "; ".join(parts)


def money_panel(idea, ymin, ymax, ystep, horizon, rate):
    c = idea["cash"]
    pts = c["months"]
    pw, ph = W - ML - MR, H - MT - MB
    uid = "c-" + "".join(ch for ch in idea["slug"] if ch.isalnum())

    def X(m):
        return ML + pw * m / float(horizon)

    def Y(v):
        return MT + ph * (ymax - max(ymin, min(ymax, v))) / float(ymax - ymin)

    out = []
    v = ymin
    while v <= ymax + 1e-6:
        cls = "base" if abs(v) < 1e-6 else "gridline"
        out.append('<line class="%s" x1="%.1f" x2="%.1f" y1="%.1f" y2="%.1f"/>' % (cls, ML, ML + pw, Y(v), Y(v)))
        out.append('<text class="tick" x="%.1f" y="%.1f" text-anchor="end" dy="0.32em">%s</text>' % (ML - 6, Y(v), kfmt(v)))
        v += ystep
    for m in range(0, horizon + 1, 6):
        out.append('<text class="tick" x="%.1f" y="%.1f" text-anchor="middle">%d</text>' % (X(m), Y(ymin) + 15, m))
    out.append('<text class="note" x="%.1f" y="%.1f" text-anchor="middle">months from now</text>' % (ML + pw / 2.0, Y(ymin) + 31))
    out.append('<text class="note" x="%.1f" y="%.1f">EUR, added up</text>' % (ML - 30, MT - 10))
    line = [(X(0), Y(0))] + [(X(p["month"]), Y(p["cum"])) for p in pts]
    d = "M" + " L".join("%.1f,%.1f" % xy for xy in line)
    area = d + " L%.1f,%.1f L%.1f,%.1f Z" % (X(horizon), Y(0), X(0), Y(0))
    y0 = Y(0)
    out.append('<clipPath id="%s-up"><rect x="0" y="0" width="%d" height="%.1f"/></clipPath>' % (uid, W, y0))
    out.append('<clipPath id="%s-dn"><rect x="0" y="%.1f" width="%d" height="%.1f"/></clipPath>' % (uid, y0, W, H - y0))
    out.append('<path class="greenwash" d="%s" clip-path="url(#%s-up)"/>' % (area, uid))
    out.append('<path class="redwash" d="%s" clip-path="url(#%s-dn)"/>' % (area, uid))
    out.append('<path class="line" d="%s"/>' % d)
    low = min(pts, key=lambda p: p["cum"])
    if low["cum"] < 0:
        out.append('<circle class="dot" cx="%.1f" cy="%.1f" r="4"/>' % (X(low["month"]), Y(low["cum"])))
        out.append('<text class="note" x="%.1f" y="%.1f" text-anchor="middle">lowest %s</text>'
                   % (X(low["month"]), Y(low["cum"]) + 16, kfmt(low["cum"])))
    be = c["breakeven"]
    if be:
        out.append('<line class="band" x1="%.1f" x2="%.1f" y1="%.1f" y2="%.1f"/>' % (X(be), X(be), MT, Y(ymin)))
        out.append('<text class="steplabel" x="%.1f" y="%.1f" text-anchor="%s">break-even, month %d</text>'
                   % (X(be) + (-4 if be > horizon * 0.7 else 4), MT + 2, "end" if be > horizon * 0.7 else "start", be))
    end = pts[-1]
    out.append('<text class="endlabel" x="%.1f" y="%.1f" dy="0.32em">%s</text>' % (X(horizon) + 6, Y(end["cum"]), kfmt(end["cum"])))
    colw = pw / float(horizon)
    for p in pts:
        tip = "Month %d\nSales this month: EUR {:,}\nHours put in: %.0f (EUR {:,})\nPaying customers: %.1f\nAdded up so far: EUR {:,}".format(
            int(round(p["revenue"])), int(round(p["cost"])), int(round(p["cum"]))) % (
            p["month"], p["dig_hours"] + p["run_hours"], p["customers"])
        out.append('<rect class="hit" x="%.1f" y="%d" width="%.1f" height="%.1f" data-tip="%s"/>'
                   % (X(p["month"]) - colw / 2, MT, colw, ph, esc(tip)))
    label = "%s: money over %d months, lowest EUR %s, end EUR %s" % (idea["name"], horizon, kfmt(low["cum"]), kfmt(end["cum"]))
    svg = '<svg viewBox="0 0 %d %d" role="img" aria-label="%s">%s</svg>' % (W, H, esc(label), "".join(out))
    rv = idea["revenue"]
    need = idea["needed"]
    if need is None:
        need_text = "Even 20 new customers a month would not break even by month 24 with these prices."
    else:
        need_text = "To break even by month 24: %.1f new customers a month (assumed %s)." % (
            need, ("%.2f" % rv["new_per_month"]).rstrip("0").rstrip("."))
    stat = "%s <b>EUR %s</b> after %d months." % (money_chip(idea, horizon), kfmt(end["cum"]), horizon)
    return ('<section class="card panel"><h3>%s</h3><p class="stat">%s</p>%s'
            '<p class="small"><b>%s</b> %s</p><details><summary>Assumptions and where they come from '
            '(confidence %s)</summary><p class="small">%s.</p><p class="small">%s</p></details></section>' % (
                esc(idea["name"]), stat, svg, esc(rv.get("model", "")), esc(need_text), esc(rv.get("confidence", "L")),
                esc(assumptions(rv, rate)), esc(rv.get("basis", ""))))


def money_section(ideas, horizon, rate):
    live = [i for i in ideas if i["live"] and i["cash"]]
    if not live:
        return '<p class="lead">No live idea has a revenue estimate yet.</p>'
    lo = min(min(p["cum"] for p in i["cash"]["months"]) for i in live)
    hi = max(max(p["cum"] for p in i["cash"]["months"]) for i in live)
    lo, hi = min(lo, 0), max(hi, 0)
    step = nice_step(max(hi - lo, 1000), 5)
    ymin = int(math.floor(lo / float(step)) * step)
    ymax = int(math.ceil(hi / float(step)) * step)
    if ymax == ymin:
        ymax = ymin + step
    return '<div class="panels">%s</div>' % "".join(money_panel(i, ymin, ymax, step, horizon, rate) for i in live)


# ---------- moats and threats ----------

def head_tip(k, n):
    meaning, deep = MEANING.get(k, ("", None))
    tip = "%s %s\n%s" % (k, n, meaning)
    if deep:
        tip += "\n7 or more: " + deep
    return esc(tip)


def glossary(moats, attacks):
    def rows(items):
        out = []
        for k, n in items:
            meaning, deep = MEANING.get(k, ("", None))
            extra = ' <span class="deep">7 or more: %s</span>' % esc(deep) if deep else ""
            out.append('<dt>%s</dt><dd><b>%s.</b> %s%s</dd>' % (k, esc(n), esc(meaning), extra))
        return "".join(out)
    terms = [
        ("Today", "what exists now, with real customers."),
        ("Reachable backed", "the score in 12-24 months, counting only changes that have a dig: a route, hours, "
                             "what must be true and a first proof."),
        ("Claimed", "the assessor's own 12-24 month guess, before checking it against the digs."),
        ("Stretch", "everything goes right."),
        ("Demand 0-5", "what customers did, never what they said. 2 = free pilots or money from people who know "
                       "the founder; 3 = a stranger paid; 4 = customers keep paying; 5 = customers come by themselves."),
        ("Economics", "does each sale make money after direct costs: pass, watch, fail, or unknown before revenue."),
        ("Not counted", "lots of code, features, integrations, switching costs and familiar screens. MicroConf: AI "
                        "makes them cheap to overcome. Where leaving really hurts, it shows under M2."),
    ]
    t = "".join('<dt class="wide">%s</dt><dd>%s</dd>' % (esc(a), esc(b)) for a, b in terms)
    return ('<div class="gloss">'
            '<div class="card"><h3>Moats: what stops a rival or the customer from replacing the product (0-10)</h3>'
            '<dl>%s</dl></div>'
            '<div class="card"><h3>Threats: what can replace it or shrink what customers can pay (0-2)</h3>'
            '<dl>%s</dl></div>'
            '<div class="card"><h3>Other terms on this page</h3><dl class="terms">%s</dl></div>'
            '</div>' % (rows(moats), rows(attacks), t))


def moat_matrix(ideas, moats):
    head = "".join('<th data-tip="%s">%s<small>%s</small></th>' % (head_tip(k, n), k, esc(n)) for k, n in moats)
    rows = []
    for i in ideas:
        cells = []
        for m in i["moats"]:
            t, b = m["today"], m["backed"]
            if t is None:
                cells.append('<td class="mcell m0" data-tip="%s %s: not assessed">-</td>' % (m["key"], esc(m["name"])))
                continue
            arrow = " <small>&rarr; %d</small>" % b if b is not None and b > t else ""
            tip = "%s %s\nToday %s, after digs %s, claimed %s, stretch %s" % (
                m["key"], m["name"], num(t), num(b), num(m["claimed"]), num(m["stretch"]))
            cells.append('<td class="mcell m%d" data-tip="%s">%d%s</td>' % (min(10, max(0, t)), esc(tip), t, arrow))
        rows.append('<tr><th class="rowh">%s</th>%s</tr>' % (esc(i["name"]), "".join(cells)))
    scale = ('<div class="scale">Moat strength today: 0 %s 10. A 7 or more (dark) is a deep moat. '
             '&rarr; shows where the dig plan takes it.</div>' % "".join(
                 '<span class="sw m%d"></span>' % v for v in range(0, 11)))
    return '<div class="card matrix">%s<table><thead><tr><th></th>%s</tr></thead><tbody>%s</tbody></table></div>' % (
        scale, head, "".join(rows))


def threat_matrix(ideas, attacks):
    head = "".join('<th data-tip="%s">%s<small>%s</small></th>' % (head_tip(k, n), k, esc(n)) for k, n in attacks)
    rows = []
    for i in ideas:
        cells = []
        for a in i["threats"]:
            t, b = a["today"], a["backed"]
            if t is None:
                cells.append('<td class="tcell zero">-</td>')
                continue
            arrow = " &rarr; %d" % b if b is not None and b < t else ""
            tip = "%s %s: %s today%s" % (a["key"], a["name"], {0: "none", 1: "moderate", 2: "high"}[t],
                                          ", %d after digs" % b if arrow else "")
            if t == 0:
                cells.append('<td class="tcell zero" data-tip="%s">0</td>' % esc(tip))
            else:
                kind = "critical" if t == 2 else "warning"
                cells.append('<td class="tcell %s" data-tip="%s"><i aria-hidden="true">%s</i>%s %d%s</td>' % (
                    kind, esc(tip), ICON[kind], "high" if t == 2 else "mod.", t, arrow))
        rows.append('<tr><th class="rowh">%s</th>%s</tr>' % (esc(i["name"]), "".join(cells)))
    return '<div class="card matrix"><table><thead><tr><th></th>%s</tr></thead><tbody>%s</tbody></table></div>' % (
        head, "".join(rows))


# ---------- details ----------

def details(i, rate):
    facts = [
        ("Demand evidence", "%s: %s. %s" % (num(i["demand"]), i["demand_text"], i["demand_note"])),
        ("Economics", "%s. %s" % (i["economics"] or "not assessed", i["economics_note"])),
        ("Moat trend", i["trend"] or "not assessed"),
        ("Changes in the claimed Reachable without a dig", "; ".join(i["unbacked"]) or "none"),
    ]
    f = "".join("<div><b>%s</b>%s</div>" % (esc(a), esc(b)) for a, b in facts)
    if i["digs"]:
        rows = "".join(
            "<tr><td>%s</td><td>%s</td><td>%s</td><td class=\"n\">%s</td><td class=\"n\">%s</td><td>%s</td><td>%s</td>"
            "<td>%s</td><td>%s</td></tr>" % (
                esc(d["label"]), esc(d["route"]), esc(d["when"]), num(d["hours"]), num(d["months"]),
                esc(d["must_be_true"]), esc(d["first_proof"]), esc(d["confidence"]), esc(d["basis"]))
            for d in i["digs"])
        digs = ('<table class="digs"><thead><tr><th>Dig</th><th>Route</th><th>When</th><th class="n">Hours</th>'
                '<th class="n">Months to proof</th><th>Must be true</th><th>First proof</th><th>Conf.</th>'
                '<th>Basis of the estimate</th></tr></thead><tbody>%s</tbody></table>' % rows)
    else:
        digs = '<p class="small">No dig plan: the Reachable score is a claim without a route.</p>'
    notes = i.get("moat_notes") or {}
    if notes:
        nrows = "".join(
            "<tr><td>%s %s</td><td class=\"n\">%s</td><td>%s</td><td>%s</td></tr>" % (
                esc(m["key"]), esc(m["name"]), num(m["today"]),
                esc(notes[m["key"]].get("failed", "")), esc(notes[m["key"]].get("future", "")))
            for m in i["moats"] if m["key"] in notes)
        digs = ('<table class="digs"><thead><tr><th>Moat</th><th class="n">Today</th><th>Where it fails</th>'
                '<th>Where it could still hold</th></tr></thead><tbody>%s</tbody></table>' % nrows) + digs
    hist = ""
    if i["history"]:
        hist = "Earlier scores (today / reachable / stretch): " + "; ".join(
            "%s v%s: %s / %s / %s" % (h.get("date"), h.get("framework", 1), num(h.get("today")),
                                       num(h.get("reachable")), num(h.get("stretch"))) for h in i["history"]) + ". "
    link = ""
    if i["report"]:
        link = 'Full report: <a href="file://%s">%s</a>' % (esc(i["report"]), esc(i["report"]))
    return ('<details class="card idea"%s><summary><span class="name">%s</span><span class="v">%s</span></summary>'
            '<div class="dbody"><div class="facts">%s</div>%s<p class="small">%s%s</p></div></details>' % (
                " open" if i.get("benchmark") else "", esc(i["name"]), esc(i["verdict"]), f, digs, esc(hist), link))


# ---------- page ----------

def tiles(ideas, rate, horizon):
    live = [i for i in ideas if i["live"]]
    best = max(live, key=lambda i: (i["backed"] if i["backed"] is not None else -1), default=None)
    deep = sum(1 for i in live for m in i["moats"] if (m["backed"] or 0) >= 7)
    passed = sum(1 for i in live if (i["demand"] or 0) >= 3)
    hours = sum(i["hours"] or 0 for i in live)
    with_cash = [i for i in live if i["cash"]]
    even = sum(1 for i in with_cash if i["cash"]["breakeven"] is not None)
    t = [
        ("Live ideas that break even in %d months" % horizon, "%d of %d" % (even, len(with_cash)),
         "on assumed prices and sales, hours at EUR %d" % rate),
        ("Best Reachable, backed by digs", num(best["backed"]) if best else "-",
         "%s, of 100; the lowest band ends at 20" % best["name"] if best else ""),
        ("Deep moats (7 or more) the digs reach", str(deep), "across %s" % count_of(len(live), "live idea")),
        ("Live ideas past the demand gate", "%d of %d" % (passed, len(live)), "a stranger has paid (level 3 or more)"),
        ("Digging planned in all live ideas", "%d h" % hours, "%s at EUR %d an hour" % (eur(hours, rate), rate)),
    ]
    return '<div class="tiles">%s</div>' % "".join(
        '<div class="card tile"><div class="label">%s</div><div class="value">%s</div><div class="note">%s</div></div>'
        % (esc(a), esc(b), esc(c)) for a, b, c in t)


def render(data):
    ideas, rate = data["ideas"], data["rate"]
    left_out = [i["name"] if i["status"].split()[0].rstrip(":,").lower() in i["name"].lower()
                else "%s (%s)" % (i["name"], i["status"].split()[0].rstrip(":,")) for i in ideas if not i["live"]]
    parts = [
        '<header><h1><a class="logo" href="moat-digger-castle.html" title="Watch the castle dig its own moat" '
        'aria-label="Watch the castle dig its own moat">' + logo_svg(38) + '</a>Moat Digger</h1>'
        + '<p>%s assessed%s. Ranked by the score digging can reach in 12-24 months, '
        'counting only changes that have a dig plan. Built %s.</p></header>' % (
            count_of(len([i for i in ideas if not i.get("benchmark")]), "idea"),
            (", plus %d outside (companies or other people's ideas) for comparison"
             % len([i for i in ideas if i.get("benchmark")]))
            if any(i.get("benchmark") for i in ideas) else "", esc(data["built"])),
        tiles(ideas, rate, data["horizon"]),
        '<h2>Where each idea stands, and where digging takes it</h2>',
        '<p class="lead">Score 0-100: moat strength minus threats from AI and copycats. The gates on the right '
        'decide first: an idea nobody has paid for is blocked, whatever its score.</p>',
        legend(),
        ranking(ideas, data["tiers"], rate, data["horizon"]),
        '<h2>Dig effort: the score after each dig, against estimated hours</h2>',
        '<p class="lead">Live ideas, same scales. Each dot is one dig; its number matches the list under the chart. '
        '<b>Hours and months are first estimates, not measured</b>; the basis of each is in the details below. '
        'Cost at %s.%s</p>' % (esc(data["rate_note"]), " Not shown: %s." % esc(", ".join(left_out)) if left_out else ""),
        effort_section(ideas, rate),
        '<h2>Money: estimated sales against the hours put in</h2>',
        '<p class="lead">Each month: sales after direct costs, minus every hour of digging, delivery and running '
        'at EUR %d an hour. Green above zero, red below. Hours already spent are not counted. <b>Prices come from '
        'each idea\'s own description; sales numbers and timing are guesses</b>, so read the line under each chart: '
        'it says how many sales a month break-even by month 24 needs.</p>' % rate,
        money_section(ideas, data["horizon"], rate),
        '<details class="card idea explain"><summary><span class="name">What the moats and threats mean</span>'
        '<span class="v">M1-M11, V1-V11 and the other terms on this page, in plain words</span></summary>'
        '<div class="dbody"><p class="lead">The 10 attacks and 8 moats (M1-M8) come from Rob Walling and Einar Vollset\'s MicroConf talk "The Only '
        'SaaS Moats Left in 2026"; M9, M10 and M11 come from Hamilton Helmer\'s 7 Powers; V11 and the gates are Moat '
        'Digger\'s own.</p>' + glossary(data["moats"], data["attacks"]) + '</div></details>',
        '<h2>Moats</h2>',
        '<p class="lead">What would stop a rival or the customer from replacing the product. Hover over a column '
        'name for its meaning, and over a cell for today, after the digs, claimed and stretch.</p>',
        moat_matrix(ideas, data["moats"]),
        '<h2>Threats today</h2>',
        '<p class="lead">0 none, 1 moderate, 2 high. V7 and V9 at 2 cap the score at 20; legal V11 at 2 caps it at 40.</p>',
        threat_matrix(ideas, data["attacks"]),
        '<h2>Details and dig plans</h2>',
        "".join(details(i, rate) for i in ideas),
        '<footer>Formula: base = best 8 of 11 moats / 80 x 70; bonus for each moat above 6; penalty = supply threats '
        'x 1 + (demand threats + legal) x 3.5; caps for kill-switch, seat collapse, legal and platform. Strict on purpose: '
        'zero threats and two moats at 8 score only 44. Rubric: %s. Data: the JSON files next to this page.</footer>'
        % esc(data["rubric"]),
    ]
    return ('<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1"><title>Moat Digger</title>'
            '<link rel="icon" href="' + FAVICON + '">'
            '<style>' + CSS + LOGO_CSS + '</style></head><body class="viz-root">' + "".join(parts) +
            '<div id="tip" role="tooltip"></div><script>' + JS + '</script></body></html>\n')
