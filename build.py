#!/usr/bin/env python3
"""Build the static Reel Ledger page (index.html) from entries.json."""
import json
import pathlib

HERE = pathlib.Path(__file__).parent
entries = json.loads((HERE / "entries.json").read_text(encoding="utf-8"))
entries.sort(key=lambda e: e["entryNo"])

data = json.dumps(entries, ensure_ascii=False).replace("</", "<\\/")

HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The Reel Ledger — insta-research log</title>
<style>
  :root{
    --bg:#101418; --panel:#171d23; --panel2:#1d242c; --line:#2a333d;
    --text:#e8edf2; --muted:#93a1b0; --accent:#e8b34b;
    --real:#3fae6a; --mixed:#d99a26; --gloss:#5b8dd9;
  }
  *{box-sizing:border-box}
  body{margin:0;background:var(--bg);color:var(--text);
    font-family:Georgia,'Times New Roman',serif;}
  header{border-bottom:3px double var(--accent);padding:28px 20px 18px;
    max-width:1060px;margin:0 auto;}
  h1{margin:0;font-size:34px;letter-spacing:.5px;font-variant:small-caps;}
  .sub{color:var(--muted);font-style:italic;margin-top:4px;font-size:15px}
  .stats{display:flex;gap:18px;flex-wrap:wrap;margin-top:14px;
    font-family:ui-monospace,Menlo,Consolas,monospace;font-size:13px;color:var(--muted)}
  .stats b{color:var(--text)}
  main{max-width:1060px;margin:0 auto;padding:18px 20px 60px}
  .controls{display:flex;gap:10px;flex-wrap:wrap;align-items:center;
    position:sticky;top:0;background:var(--bg);padding:12px 0;z-index:5}
  input[type=search]{flex:1;min-width:220px;padding:10px 12px;border-radius:8px;
    border:1px solid var(--line);background:var(--panel);color:var(--text);font-size:15px}
  select{padding:10px;border-radius:8px;border:1px solid var(--line);
    background:var(--panel);color:var(--text);font-size:14px}
  .count{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:13px;color:var(--muted)}
  .entry{background:var(--panel);border:1px solid var(--line);border-radius:10px;
    padding:16px 18px;margin:12px 0}
  .entry:hover{border-color:#3a4653}
  .top{display:flex;gap:10px;align-items:baseline;flex-wrap:wrap}
  .no{font-family:ui-monospace,Menlo,Consolas,monospace;color:var(--accent);
    font-size:14px;font-weight:700}
  .title{font-size:19px;font-weight:700}
  .meta{color:var(--muted);font-size:13.5px;font-style:italic}
  .badge{margin-left:auto;font-family:ui-monospace,Menlo,Consolas,monospace;
    font-size:11.5px;padding:3px 9px;border-radius:20px;border:1px solid var(--line);
    text-transform:uppercase;letter-spacing:.6px;white-space:nowrap}
  .badge.real{color:var(--real);border-color:var(--real)}
  .badge.mixed{color:var(--mixed);border-color:var(--mixed)}
  .badge.gloss{color:var(--gloss);border-color:var(--gloss)}
  .verdict{margin:9px 0 4px;font-size:15.5px}
  .summary{color:#c7d0da;font-size:15px;line-height:1.45;margin:4px 0}
  .notes{color:var(--muted);font-size:13.5px;font-style:italic;margin-top:6px}
  .tags{margin-top:9px;display:flex;gap:6px;flex-wrap:wrap}
  .tag{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:11.5px;
    background:var(--panel2);border:1px solid var(--line);border-radius:6px;padding:2px 7px;color:var(--muted)}
  a{color:var(--accent);text-decoration:none}
  a:hover{text-decoration:underline}
  .src{font-size:13px;margin-top:8px;display:inline-block}
  footer{max-width:1060px;margin:0 auto;padding:0 20px 40px;color:var(--muted);
    font-size:13px;font-style:italic}
  .empty{color:var(--muted);font-style:italic;padding:30px 0;text-align:center}
</style>
</head>
<body>
<header>
  <h1>The Reel Ledger</h1>
  <div class="sub">A fact-check log of shared reels &amp; posts — real or not, with the receipts.</div>
  <div class="stats" id="stats"></div>
</header>
<main>
  <div class="controls">
    <input type="search" id="q" placeholder="Search titles, creators, verdicts, tags…">
    <select id="tone">
      <option value="">All verdicts</option>
      <option value="real">Mostly real</option>
      <option value="mixed">Mixed</option>
      <option value="gloss">Glossed / framed</option>
    </select>
    <select id="platform">
      <option value="">All platforms</option>
      <option value="instagram">Instagram</option>
      <option value="youtube">YouTube</option>
    </select>
    <select id="sort">
      <option value="desc">Newest first</option>
      <option value="asc">Oldest first</option>
    </select>
    <span class="count" id="count"></span>
  </div>
  <div id="list"></div>
</main>
<footer>Static snapshot of the insta-research log. Entries #1–#178 carry condensed one-line findings and month-precision dates (shown as the 1st, flagged in each entry's notes); the full text of every entry lives in the research log. Two Threads entries (#22, #35) are filed as Instagram.</footer>
<script>
const ENTRIES = __DATA__;
const list = document.getElementById('list');
const q = document.getElementById('q'), tone = document.getElementById('tone'),
      platform = document.getElementById('platform'), sort = document.getElementById('sort'),
      count = document.getElementById('count'), stats = document.getElementById('stats');
const tones = {real:0, mixed:0, gloss:0};
ENTRIES.forEach(e => { if (tones[e.verdictTone] !== undefined) tones[e.verdictTone]++; });
stats.innerHTML = '<span><b>' + ENTRIES.length + '</b> entries</span>' +
  '<span><b>' + tones.real + '</b> mostly real</span>' +
  '<span><b>' + tones.mixed + '</b> mixed</span>' +
  '<span><b>' + tones.gloss + '</b> glossed</span>' +
  '<span>#' + ENTRIES[0].entryNo + ' – #' + ENTRIES[ENTRIES.length-1].entryNo + '</span>';
function esc(s){ return String(s||'').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c])); }
function render(){
  const needle = q.value.trim().toLowerCase();
  let rows = ENTRIES.filter(e => {
    if (tone.value && e.verdictTone !== tone.value) return false;
    if (platform.value && e.platform !== platform.value) return false;
    if (needle){
      const hay = [e.title, e.creator, e.verdict, e.summary, e.tags, '#'+e.entryNo].join(' ').toLowerCase();
      if (!hay.includes(needle)) return false;
    }
    return true;
  });
  rows.sort((a,b) => sort.value === 'asc' ? a.entryNo - b.entryNo : b.entryNo - a.entryNo);
  count.textContent = rows.length + ' shown';
  if (!rows.length){ list.innerHTML = '<div class="empty">No entries match.</div>'; return; }
  list.innerHTML = rows.map(e => {
    const tags = (e.tags||'').split(',').map(t=>t.trim()).filter(Boolean)
      .map(t=>'<span class="tag">'+esc(t)+'</span>').join('');
    return '<article class="entry">' +
      '<div class="top"><span class="no">#' + e.entryNo + '</span>' +
      '<span class="title">' + esc(e.title) + '</span>' +
      '<span class="badge ' + esc(e.verdictTone) + '">' + esc(e.verdictTone) + '</span></div>' +
      '<div class="meta">' + esc(e.creator) + ' · ' + esc(e.platform) + ' · ' + esc(e.postedDate) + '</div>' +
      '<p class="verdict"><b>Verdict:</b> ' + esc(e.verdict) + '</p>' +
      '<p class="summary">' + esc(e.summary) + '</p>' +
      (e.notes ? '<div class="notes">' + esc(e.notes) + '</div>' : '') +
      (tags ? '<div class="tags">' + tags + '</div>' : '') +
      '<a class="src" href="' + esc(e.link) + '" target="_blank" rel="noopener">View original post ↗</a>' +
      '</article>';
  }).join('');
}
[q, tone, platform, sort].forEach(el => el.addEventListener('input', render));
render();
</script>
</body>
</html>
"""

out = HTML.replace("__DATA__", data)
(HERE / "index.html").write_text(out, encoding="utf-8")
print("index.html bytes:", len(out.encode("utf-8")), "entries:", len(entries))
