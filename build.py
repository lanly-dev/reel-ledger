#!/usr/bin/env python3
"""Build the static Reel Ledger page (index.html) from entries.json.

Mirrors the design of the Reel Ledger app in Muse: warm paper palette,
serif/mono pairing, double-rule header, mono stats strip, hairline-divided
rows with a number gutter, and the tilted verdict stamp.
"""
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
<title>The Reel Ledger</title>
<link rel="icon" type="image/png" sizes="64x64" href="favicon-64.png?v=12">
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png?v=12">
<link rel="apple-touch-icon" sizes="180x180" href="apple-touch-icon.png?v=12">
<style>
  :root{
    --bg:#faf7f1; --surface:#fffdf8; --text:#1c1917; --dim:#78716c;
    --border:#e3ddd2; --accent:#c2410c; --radius:6px;
    --real:#0f766e; --gloss:#c2410c; --mixed:#b45309;
    color-scheme:light dark;
  }
  @media (prefers-color-scheme: dark){
    :root{
      --bg:#17140f; --surface:#211d16; --text:#f0ead9; --dim:#a39a86;
      --border:#3a3428; --accent:#fb7c3c;
      --real:#2dd4bf; --gloss:#fb7c3c; --mixed:#f59e0b;
    }
  }
  *{box-sizing:border-box}
  body{margin:0;background:var(--bg);color:var(--text);
    font-family:system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;}
  .serif{font-family:'Iowan Old Style',Palatino,'Palatino Linotype',Georgia,serif}
  .mono{font-family:ui-monospace,'SF Mono',Menlo,Consolas,monospace}
  main{max-width:768px;margin:0 auto;padding:20px 16px 64px}
  header{border-bottom:4px double var(--text);padding-bottom:12px}
  h1{margin:0;font-size:30px;font-weight:700;line-height:1}
  .tagline{color:var(--dim);font-size:14px;margin-top:4px}
  .stats{display:flex;flex-wrap:wrap;gap:4px 20px;margin-top:12px;font-size:14px}
  .stats dt{display:inline;color:var(--dim)}
  .stats dd{display:inline;margin:0;font-weight:700}
  .stats .s-real{color:var(--real)} .stats .s-gloss{color:var(--gloss)} .stats .s-mixed{color:var(--mixed)}
  .controls{margin-top:16px}
  input[type=search]{width:100%;background:var(--surface);border:1px solid var(--border);
    border-radius:var(--radius);padding:10px 12px;font-size:16px;color:var(--text)}
  .selrow{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px;align-items:center}
  select{background:var(--surface);border:1px solid var(--border);border-radius:var(--radius);
    padding:8px;font-size:14px;color:var(--text);min-height:2rem}
  .chip{border:1px solid var(--accent);color:var(--accent);background:none;border-radius:var(--radius);
    padding:8px;font-size:14px;cursor:pointer;min-height:2rem}
  .showing{font-size:12px;color:var(--dim);margin-top:8px}
  ol{list-style:none;margin:8px 0 0;padding:0}
  li{padding:16px 0;border-top:1px solid var(--border)}
  li:first-child{border-top:none}
  .row{display:flex;gap:12px}
  .gutter{width:56px;flex-shrink:0;text-align:right;font-size:18px;font-weight:700;padding-top:2px}
  .thumb{width:72px;height:96px;object-fit:cover;border-radius:var(--radius);border:1px solid var(--border);flex-shrink:0;background:var(--surface)}
  .col{flex:1;min-width:0}
  .creator{font-weight:600;font-size:16px}
  .meta{font-size:11px;text-transform:uppercase;letter-spacing:.08em;color:var(--dim);margin-left:6px}
  h3{margin:2px 0 0;font-size:16px;font-weight:700;line-height:1.35}
  .stamp{display:inline-block;max-width:100%;transform:rotate(-1deg);border:2px solid;
    border-radius:2px;padding:2px 8px;margin-top:6px;font-size:11px;font-weight:700;
    text-transform:uppercase;letter-spacing:.06em;line-height:1.4}
  .stamp.real{color:var(--real);border-color:var(--real)}
  .stamp.gloss{color:var(--gloss);border-color:var(--gloss)}
  .stamp.mixed{color:var(--mixed);border-color:var(--mixed)}
  .tags{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}
  .tag{border:1px solid var(--border);border-radius:999px;padding:2px 8px;font-size:12px;
    color:var(--dim);background:none;cursor:pointer}
  .tag:hover{border-color:var(--dim)}
  .actions{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin-top:8px}
  .btn{border:1px solid var(--border);border-radius:var(--radius);padding:6px 12px;
    font-size:14px;background:none;color:var(--text);cursor:pointer;min-height:2rem;
    text-decoration:none;display:inline-block}
  .btn.watch{color:var(--accent);font-weight:500}
  .statuswrap{margin-left:auto;display:flex;align-items:center;gap:6px}
  .statuslabel{font-size:12px;color:var(--dim)}
  .statuswrap select{padding:6px;font-size:14px}
  .findings{margin-top:12px;border-left:2px solid var(--border);padding-left:12px}
  .findings p{margin:0;font-size:14px;line-height:1.6}
  .findings .note{font-style:italic;color:var(--dim);margin-top:6px}
  .findings .stampmeta{font-size:12px;color:var(--dim);margin-top:8px}
  .empty{color:var(--dim);font-style:italic;padding:24px 0}
  footer{max-width:768px;margin:0 auto;padding:0 16px 40px;color:var(--dim);
    font-size:12.5px;font-style:italic}
</style>
</head>
<body>
<main>
  <header>
    <h1 class="serif">The Reel Ledger</h1>
    <div class="tagline">Every reel checked, stamped, and filed for later research.</div>
    <dl class="stats mono" id="stats"></dl>
  </header>

  <section class="controls" aria-label="Search, filter and sort">
    <input type="search" id="q" placeholder="Search creator, title, verdict, tags…">
    <div class="selrow">
      <select id="platform" aria-label="Platform">
        <option value="">All platforms</option>
        <option value="instagram">Instagram</option>
        <option value="youtube">YouTube</option>
      </select>
      <select id="tone" aria-label="Verdict">
        <option value="">All verdicts</option>
        <option value="real">Verified real</option>
        <option value="gloss">Real, with a gloss</option>
        <option value="mixed">Mixed</option>
      </select>
      <select id="status" aria-label="Status">
        <option value="">All statuses</option>
        <option value="filed">Filed</option>
        <option value="revisit">To revisit</option>
        <option value="followed_up">Followed up</option>
      </select>
      <select id="sort" aria-label="Sort">
        <option value="newest">Newest entry first</option>
        <option value="oldest">Oldest entry first</option>
        <option value="posted_desc">Posted: newest first</option>
        <option value="posted_asc">Posted: oldest first</option>
        <option value="creator">Creator A–Z</option>
        <option value="verdict">Verdict: real first</option>
      </select>
      <button class="chip" id="tagchip" hidden></button>
    </div>
    <p class="showing mono" id="showing"></p>
  </section>

  <ol id="list"></ol>
</main>
<footer>Static snapshot of the insta-research log, synced from the Reel Ledger in Muse. Entries #1–#178 carry condensed one-line findings and month-precision dates (shown as the 1st, flagged in each entry's notes); Threads #22/#35 are filed as Instagram.</footer>
<script>
const ENTRIES = __DATA__;
const TONE = {real:{label:'Verified real'}, gloss:{label:'Real, with a gloss'}, mixed:{label:'Mixed'}};
const STATUS = {filed:'Filed', revisit:'To revisit', followed_up:'Followed up'};
const MONTHS = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
let activeTag = '';
const $ = id => document.getElementById(id);
const list = $('list'), q = $('q'), toneSel = $('tone'), platformSel = $('platform'),
      statusSel = $('status'), sortSel = $('sort'), showing = $('showing'), tagchip = $('tagchip');

const creators = new Set(ENTRIES.map(e => e.creator));
const counts = {real:0, gloss:0, mixed:0};
ENTRIES.forEach(e => { if (counts[e.verdictTone] !== undefined) counts[e.verdictTone]++; });
const revisit = ENTRIES.filter(e => e.status === 'revisit').length;
$('stats').innerHTML =
  '<span><dt>entries</dt> <dd>' + ENTRIES.length + '</dd></span>' +
  '<span><dt class="s-real">verified real</dt> <dd>' + counts.real + '</dd></span>' +
  '<span><dt class="s-gloss">with a gloss</dt> <dd>' + counts.gloss + '</dd></span>' +
  '<span><dt class="s-mixed">mixed</dt> <dd>' + counts.mixed + '</dd></span>' +
  '<span><dt>creators</dt> <dd>' + creators.size + '</dd></span>' +
  '<span><dt>to revisit</dt> <dd>' + revisit + '</dd></span>';

function esc(s){ return String(s||'').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c])); }
function fmtDate(d){
  if (!d) return 'date n/a';
  const p = d.split('-'); if (p.length < 3) return d;
  return MONTHS[parseInt(p[1],10)-1] + ' ' + parseInt(p[2],10) + ', ' + p[0];
}
const toneRank = {real:0, gloss:1, mixed:2};
function render(){
  const needle = q.value.trim().toLowerCase();
  let rows = ENTRIES.filter(e => {
    if (platformSel.value && e.platform !== platformSel.value) return false;
    if (toneSel.value && e.verdictTone !== toneSel.value) return false;
    if (statusSel.value && e.status !== statusSel.value) return false;
    if (activeTag && !(e.tags||'').split(',').map(t=>t.trim()).includes(activeTag)) return false;
    if (needle){
      const hay = [e.creator, e.title, e.verdict, e.tags, e.summary].join(' ').toLowerCase();
      if (!hay.includes(needle)) return false;
    }
    return true;
  });
  const by = {
    newest:(a,b)=>b.entryNo-a.entryNo,
    oldest:(a,b)=>a.entryNo-b.entryNo,
    posted_desc:(a,b)=>String(b.postedDate).localeCompare(String(a.postedDate)) || b.entryNo-a.entryNo,
    posted_asc:(a,b)=>String(a.postedDate).localeCompare(String(b.postedDate)) || a.entryNo-b.entryNo,
    creator:(a,b)=>String(a.creator).localeCompare(String(b.creator)) || b.entryNo-a.entryNo,
    verdict:(a,b)=>(toneRank[a.verdictTone]-toneRank[b.verdictTone]) || b.entryNo-a.entryNo
  };
  rows.sort(by[sortSel.value] || by.newest);
  showing.textContent = 'showing ' + rows.length + ' of ' + ENTRIES.length;
  tagchip.hidden = !activeTag;
  if (activeTag) tagchip.textContent = 'tag: ' + activeTag + ' ✕';
  if (!rows.length){ list.innerHTML = '<div class="empty">No entries match.</div>'; return; }
  list.innerHTML = rows.map(e => {
    const tags = (e.tags||'').split(',').map(t=>t.trim()).filter(Boolean)
      .map(t=>'<button class="tag" data-tag="' + esc(t) + '">' + esc(t) + '</button>').join('');
    const toneLabel = (TONE[e.verdictTone]||{}).label || e.verdictTone;
    const statusLabel = STATUS[e.status] || e.status;
    return '<li><div class="row">' +
      '<div class="gutter mono">#' + e.entryNo + '</div>' +
      '<img class="thumb" loading="lazy" alt="" src="thumbs/' + e.entryNo + '.jpg" onerror="this.remove()">' +
      '<div class="col">' +
        '<div><span class="creator">' + esc(e.creator) + '</span>' +
        '<span class="meta mono">' + esc(e.platform) + ' · ' + esc(fmtDate(e.postedDate)) + '</span></div>' +
        '<h3 class="serif">' + esc(e.title) + '</h3>' +
        '<span class="stamp serif ' + esc(e.verdictTone) + '" title="' + esc(e.verdict) + '">' + esc(e.verdict) + '</span>' +
        (tags ? '<div class="tags">' + tags + '</div>' : '') +
        '<div class="actions">' +
          '<button class="btn findings-btn" aria-expanded="false">Findings</button>' +
          (e.link ? '<a class="btn watch" href="' + esc(e.link) + '" target="_blank" rel="noopener">Watch ↗</a>' : '') +
          '<span class="statuswrap"><span class="statuslabel">Status</span>' +
          '<select disabled aria-label="Status"><option>' + esc(statusLabel) + '</option></select></span>' +
        '</div>' +
        '<div class="findings" hidden>' +
          '<p>' + esc(e.summary) + '</p>' +
          (e.notes ? '<p class="note">Note: ' + esc(e.notes) + '</p>' : '') +
          '<div class="stampmeta mono">stamp: ' + esc(toneLabel) + ' · status: ' + esc(statusLabel) + '</div>' +
        '</div>' +
      '</div></div></li>';
  }).join('');
}
[q, toneSel, platformSel, statusSel, sortSel].forEach(el => el.addEventListener('input', render));
tagchip.addEventListener('click', () => { activeTag = ''; render(); });
list.addEventListener('click', ev => {
  const tagBtn = ev.target.closest('.tag');
  if (tagBtn){ activeTag = (activeTag === tagBtn.dataset.tag) ? '' : tagBtn.dataset.tag; render(); return; }
  const fBtn = ev.target.closest('.findings-btn');
  if (fBtn){
    const box = fBtn.closest('.col').querySelector('.findings');
    const open = box.hidden;
    box.hidden = !open;
    fBtn.setAttribute('aria-expanded', String(open));
    fBtn.textContent = open ? 'Hide findings' : 'Findings';
  }
});
render();
</script>
</body>
</html>
"""

out = HTML.replace("__DATA__", data)
(HERE / "index.html").write_text(out, encoding="utf-8")
print("index.html bytes:", len(out.encode("utf-8")), "entries:", len(entries))
