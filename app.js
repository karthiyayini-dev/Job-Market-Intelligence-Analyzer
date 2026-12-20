const $ = id => document.getElementById(id);
const mine = new Set();
const uniq = a => [...new Set(a)].sort();
const esc = s => String(s).replace(/[&<>"]/g, c => `&#${c.charCodeAt(0)};`);
const count = a => Object.entries(a.reduce((m,k) => (m[k]=(m[k]||0)+1, m), {})).sort((x,y) => y[1]-x[1]);
const median = a => { a.sort((x,y)=>x-y); const m=a.length>>1; return a.length%2 ? a[m] : (a[m-1]+a[m])/2; };
// A job is "open" to you when you have at least 70% of its listed skills
const fits = j => j.s.length && j.s.filter(s => mine.has(s)).length / j.s.length >= .7;

function bars(id, rows, fmt, hi) {
  const max = Math.max(...rows.map(r => r[1]), 1);
  $(id).innerHTML = rows.map(([k,v]) =>
    `<div class="row ${hi && mine.has(k) ? "mine" : ""}"><span>${esc(k)}</span><div class="bar" style="width:${v/max*100}%"></div><span>${fmt(v)}</span></div>`
  ).join("") || "No jobs match. Change the filters.";
}

function render() {
  const jobs = DATA.jobs.filter(j => (!$("city").value || j.c === $("city").value) && (!$("role").value || j.t === $("role").value));
  $("count").textContent = `${jobs.length} of ${DATA.total} postings`;
  bars("skills", count(jobs.flatMap(j => j.s)).slice(0,10), v => Math.round(v/jobs.length*100)+"%", true);
  bars("salary", uniq(jobs.map(j => j.t)).map(t => [t, median(jobs.filter(j => j.t===t && j.p != null).map(j => j.p)) || 0]).sort((a,b) => b[1]-a[1]), v => v.toFixed(1));
  bars("cities", count(jobs.map(j => j.c)).slice(0,8), v => v);

  const open = jobs.filter(fits).length;
  $("verdict").textContent = mine.size
    ? `${open} jobs match your skills (you have at least 70% of what they ask for).`
    : "Pick your skills to check your match.";

  let best = ["", 0];
  for (const s of uniq(jobs.flatMap(j => j.s))) {
    if (mine.has(s)) continue;
    mine.add(s);
    const gain = jobs.filter(fits).length - open;
    mine.delete(s);
    if (gain > best[1]) best = [s, gain];
  }
  $("next").textContent = best[1]
    ? `Learn ${best[0]}. It would open ${best[1]} more jobs.`
    : "Tick a few more skills to get a suggestion.";
}

for (const [id, key, all] of [["city","c","All cities"],["role","t","All roles"]]) {
  $(id).innerHTML = `<option value="">${all}</option>` + uniq(DATA.jobs.map(j => j[key])).map(v => `<option>${esc(v)}</option>`).join("");
  $(id).onchange = render;
}
for (const s of uniq(DATA.jobs.flatMap(j => j.s))) {
  const b = document.createElement("button");
  b.textContent = s; b.setAttribute("aria-pressed", "false");
  b.onclick = () => { mine.has(s) ? mine.delete(s) : mine.add(s); b.setAttribute("aria-pressed", mine.has(s)); render(); };
  $("chips").append(b);
}
const peak = Math.max(...DATA.monthly.map(m => m[1]), 1);
$("trend").innerHTML = DATA.monthly.map(([m,v]) => `<div>${v}<i style="height:${v/peak*75}%"></i>${esc(m.slice(5))}/${esc(m.slice(2,4))}</div>`).join("");
render();
