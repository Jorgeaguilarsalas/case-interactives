{
'use strict';
/* Lifecycle Cockpit Nord – Demo mit synthetischen Daten.
   Lädt CSV-Exporte, baut daraus eine SQLite-Datenbank im Browser (sql.js),
   führt die SQL-Pipeline aus (sql/*.sql) und stellt die Ergebnisse dar. */

const SOURCES = [
  {file:'fleet_master.csv', sys:'Flottensystem', exp:'Fahrzeugstamm der aktiven Flotte', cad:'täglich', owner:'Fleet Operations', key:['vehicle_id']},
  {file:'telematics_odometer.csv', sys:'Telematik-Plattform', exp:'Kilometerstände, 28 Tage', cad:'täglich', owner:'Fleet Operations', key:['vehicle_id','reading_date']},
  {file:'rental_contracts.csv', sys:'Mietvertragssystem', exp:'Mietverträge, 90 Tage (gebuchte und bereitgestellte Gruppe)', cad:'täglich', owner:'Operations', key:['rental_id']},
  {file:'reservations_on_books.csv', sys:'Reservierungssystem', exp:'Buchungsstand 35 Tage + Vorjahreskurve', cad:'täglich', owner:'Revenue Management', key:['station_id','group_code','rental_date']},
  {file:'workshop_orders.csv', sys:'Werkstattmanagement', exp:'Werkstattaufträge mit Schrittdauern, 180 Tage', cad:'täglich', owner:'Instandhaltung', key:['order_id']},
  {file:'damage_cases.csv', sys:'Schadenmanagement', exp:'Schadenfälle und Rückflüsse, 180 Tage', cad:'täglich', owner:'Schadenmanagement', key:['case_id']},
  {file:'buyback_contracts.csv', sys:'Einkauf / Vertragsverwaltung', exp:'Rückkaufvereinbarungen', cad:'wöchentlich', owner:'Fleet Einkauf', key:['contract_id']},
  {file:'lease_contracts.csv', sys:'Einkauf / Vertragsverwaltung', exp:'Leasingverträge', cad:'wöchentlich', owner:'Fleet Einkauf', key:['lease_id']},
  {file:'book_values.csv', sys:'Anlagenbuchhaltung', exp:'Buchwerte zum Monatsende', cad:'monatlich', owner:'Fleet Controlling', key:['vehicle_id']},
  {file:'residual_curves.csv', sys:'Restwertanbieter (fiktiv)', exp:'Restwertkurven je Modell und Alter', cad:'monatlich', owner:'Remarketing', key:['model_key','age_months']},
  {file:'remarketing_sales.csv', sys:'Remarketing', exp:'Verkaufserlöse, 8 Wochen', cad:'wöchentlich', owner:'Remarketing', key:['sale_id']},
  {file:'parameters.csv', sys:'Fleet Controlling', exp:'Steuerungsparameter', cad:'monatlich', owner:'Fleet Controlling', key:['parameter']},
  {file:'decision_log.csv', sys:'Lifecycle Cockpit', exp:'Entscheidungsprotokoll der Vorwoche', cad:'wöchentlich', owner:'Fleet Planning', key:['vehicle_id']},
  {file:'stations.csv', sys:'Stammdaten', exp:'Stationen', cad:'bei Änderung', owner:'Operations', key:['station_id']},
  {file:'vehicle_groups.csv', sys:'Stammdaten', exp:'Fahrzeuggruppen, Erlös- und Kostensätze', cad:'monatlich', owner:'Fleet Controlling', key:['group_code']},
  {file:'models.csv', sys:'Stammdaten', exp:'Modelle', cad:'bei Änderung', owner:'Fleet Einkauf', key:['model_key']},
  {file:'transfer_costs.csv', sys:'Stammdaten', exp:'Transferkosten zwischen Stationen', cad:'monatlich', owner:'Operations', key:['from_station','to_station']}
];
const SQL_FILES = ['sql/10_base.sql','sql/20_demand.sql','sql/30_value.sql','sql/40_decision.sql'];
const $ = id => document.getElementById(id);
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const nf0 = new Intl.NumberFormat('de-DE',{maximumFractionDigits:0});
const nf1 = new Intl.NumberFormat('de-DE',{minimumFractionDigits:1,maximumFractionDigits:1});
const nf2 = new Intl.NumberFormat('de-DE',{minimumFractionDigits:2,maximumFractionDigits:2});
const eur = v => v == null ? '–' : nf0.format(Math.round(v)) + ' €';
const seur = v => v == null ? '–' : (v > 0 ? '+' : v < 0 ? '−' : '±') + nf0.format(Math.abs(Math.round(v))) + ' €';
const meur = v => nf1.format(v / 1e6) + ' Mio. €';
const amp = a => `<span class="amp ${esc(a)}"><i></i>${esc(a)}</span>`;

let SQL = null, db = null;
const S = {raw:{}, orig:{}, replaced:{}, views:[], rec:[], recById:{}, page:0, sort:{k:'haltewert', d:1}};

/* ---------- CSV ---------- */
function parseCSV(text){
  const rows = []; let row = [], f = '', q = false;
  for (let i = 0; i < text.length; i++){
    const c = text[i];
    if (q){ if (c === '"'){ if (text[i+1] === '"'){ f += '"'; i++; } else q = false; } else f += c; }
    else if (c === '"') q = true;
    else if (c === ','){ row.push(f); f = ''; }
    else if (c === '\n'){ row.push(f); rows.push(row); row = []; f = ''; }
    else if (c !== '\r') f += c;
  }
  if (f !== '' || row.length){ row.push(f); rows.push(row); }
  return rows.filter(r => r.length > 1 || r[0] !== '');
}
const isNum = x => /^-?\d+(\.\d+)?([eE][-+]?\d+)?$/.test(x);
function createTable(name, text){
  const rows = parseCSV(text); const head = rows[0]; const data = rows.slice(1);
  const types = head.map((h, j) => { const v = data.map(r => r[j]).filter(x => x !== '' && x != null); return v.length && v.every(isNum) ? 'REAL' : 'TEXT'; });
  db.run(`DROP TABLE IF EXISTS "${name}"`);
  db.run(`CREATE TABLE "${name}" (${head.map((h, j) => `"${h.replace(/"/g,'')}" ${types[j]}`).join(',')})`);
  const st = db.prepare(`INSERT INTO "${name}" VALUES (${head.map(() => '?').join(',')})`);
  db.run('BEGIN');
  for (const r of data){ st.run(head.map((h, j) => { const x = r[j]; return x === '' || x == null ? null : types[j] === 'REAL' ? Number(x) : x; })); }
  db.run('COMMIT'); st.free();
  return {head, n: data.length};
}
function q(sql){ const res = db.exec(sql); if (!res.length) return []; const {columns, values} = res[0]; return values.map(v => Object.fromEntries(columns.map((c, i) => [c, v[i]]))); }

/* ---------- Laden und Rechnen ---------- */
async function loadEngine(){
  try { SQL = await initSqlJs({locateFile: f => 'vendor/' + f}); }
  catch (e){
    await new Promise((ok, ko) => { const s = document.createElement('script'); s.src = 'vendor/sql-asm.js'; s.onload = ok; s.onerror = ko; document.head.appendChild(s); });
    SQL = await initSqlJs();
  }
}
async function fetchAll(){
  let i = 0;
  for (const s of SOURCES){
    const r = await fetch('data/' + s.file); if (!r.ok) throw new Error('Datei fehlt: ' + s.file);
    S.raw[s.file] = S.orig[s.file] = await r.text();
    $('prog').textContent = `(${++i}/${SOURCES.length} Quellen)`;
  }
  S.sqlText = [];
  for (const f of SQL_FILES){ const r = await fetch(f); S.sqlText.push({file:f, text: await r.text()}); }
  S.views = [];
  for (const {file, text} of S.sqlText){
    const re = /((?:--[^\n]*\n)*)CREATE VIEW (\w+) AS([\s\S]*?);\s*(?=\n--|\nCREATE|$)/g; let m;
    while ((m = re.exec(text))){ S.views.push({name:m[2], file, comment:m[1].replace(/--\s?/g,'').trim(), sql:'CREATE VIEW ' + m[2] + ' AS' + m[3] + ';'}); }
  }
}
function build(){
  if (db) db.close();
  db = new SQL.Database();
  for (const s of SOURCES){ const t = createTable(s.file.replace('.csv',''), S.raw[s.file]); s.head = t.head; s.n = t.n; if (!s.origHead) s.origHead = t.head; }
  for (const {text} of S.sqlText) db.exec(text);
  S.P = q('SELECT * FROM v_params')[0];
  S.rec = q(`SELECT r.*, s.station_name FROM v_recommendation r JOIN stations s ON s.station_id = r.station_id`);
  S.recById = Object.fromEntries(S.rec.map(r => [r.vehicle_id, r]));
  S.bal = q('SELECT * FROM v_station_balance');
  S.upg = q('SELECT * FROM v_upgrades_30');
  S.kpi = q('SELECT * FROM v_region_kpi')[0];
  S.def = q('SELECT vehicle_id, channel, slot, rnk, action, reason, haltewert, value_now, station_id, group_code, contract_type, due_days FROM v_defleet_list ORDER BY channel, rnk');
  S.stations = q('SELECT * FROM stations');
  S.groups = q('SELECT * FROM vehicle_groups ORDER BY group_code');
  S.tr = S.rec.filter(r => r.action.startsWith('Transfer'));
  quality();
}

/* ---------- Datenqualität ---------- */
function quality(){
  const fleet = new Set(q('SELECT vehicle_id FROM fleet_master').map(r => r.vehicle_id));
  for (const s of SOURCES){
    const t = s.file.replace('.csv','');
    const keys = s.key.filter(k => s.head.includes(k));
    const kexpr = keys.map(k => `"${k}"`).join(',');
    s.dup = keys.length ? q(`SELECT COUNT(*) AS n FROM (SELECT ${kexpr} FROM "${t}" GROUP BY ${kexpr} HAVING COUNT(*) > 1)`)[0].n : 0;
    s.nulls = keys.length ? q(`SELECT COUNT(*) AS n FROM "${t}" WHERE ${keys.map(k => `"${k}" IS NULL`).join(' OR ')}`)[0].n : 0;
    s.orphans = (s.head.includes('vehicle_id') && t !== 'fleet_master') ? q(`SELECT DISTINCT vehicle_id FROM "${t}"`).filter(r => !fleet.has(r.vehicle_id)).length : null;
    s.schemaOk = s.origHead.every(h => s.head.includes(h));
  }
}

/* ---------- Navigation ---------- */
function route(){
  const h = (location.hash || '#uebersicht').slice(1).toLowerCase();
  let v = h, fz = null;
  if (h.startsWith('fz-')){ v = 'fahrzeug'; fz = h.toUpperCase(); }
  if (!$('v-' + v)) v = 'uebersicht';
  document.querySelectorAll('section.view').forEach(s => s.hidden = s.id !== 'v-' + v);
  document.querySelectorAll('#tabs a').forEach(a => a.classList.toggle('on', a.dataset.v === v));
  if (v === 'fahrzeug') showVehicle(fz || $('fz-id').value.trim().toUpperCase() || 'FZ-1042');
}

/* ---------- Übersicht ---------- */
function covClass(c){ return c == null ? '' : c >= 1 ? 'r' : c >= 0.6 ? 'g' : 'y'; }
function renderOverview(){
  const k = S.kpi, P = S.P;
  const sale = S.def.filter(d => d.channel === 'Verkauf' && d.slot === 'Diese Woche').length;
  const ret = S.def.filter(d => d.channel === 'Rückgabe' && d.slot === 'Diese Woche').length;
  $('cutoff').textContent = 'Datenstichtag ' + P.cutoff.split('-').reverse().join('.');
  $('finding').textContent = `Diese Woche: ${sale} Verkäufe, ${ret} Rückgaben und ${S.tr.length} Transfers vorgeschlagen`;
  const balS = S.bal.filter(b => b.vehicles >= 5);
  const hi = balS.reduce((a, b) => b.coverage_ratio > a.coverage_ratio ? b : a, balS[0]);
  const lo = balS.reduce((a, b) => b.coverage_ratio < a.coverage_ratio ? b : a, balS[0]);
  const gname = g => (S.groups.find(x => x.group_code === g) || {}).group_name || g;
  const up = S.upg.find(u => u.station_id === hi.station_id && u.group_code === hi.group_code);
  $('finding2').textContent = `${nf0.format(k.vehicles)} Fahrzeuge an ${S.stations.length} Stationen in Norddeutschland. Engpass: ${hi.station_id} ${gname(hi.group_code)} (Abdeckung ${nf2.format(hi.coverage_ratio)}${up ? ', ' + nf0.format(up.upgrade_rate * 100) + ' % erzwungene Upgrades in 30 Tagen' : ''}). Größter Überbestand: ${lo.station_id} ${gname(lo.group_code)} (Abdeckung ${nf2.format(lo.coverage_ratio)}).`;
  const util = q('SELECT SUM(rental_days_30) AS d, COUNT(*) * 30.0 AS c FROM v_util_30')[0];
  $('kpis').innerHTML = [
    [nf0.format(k.vehicles), 'Fahrzeuge aktiv'],
    [nf0.format(util.d / util.c * 100) + ' %', 'Auslastung 30 Tage (finanziell)'],
    [nf0.format(k.workshop_today), 'heute in der Werkstatt'],
    [`<span style="color:var(--g)">${k.n_green}</span> · <span style="color:var(--y)">${k.n_yellow}</span> · <span style="color:var(--r)">${k.n_red}</span>`, 'Ampel grün · gelb · rot'],
    [meur(k.book_value_total), 'Buchwert Flotte'],
    [seur(k.atrisk_market_minus_book), 'Marktwert − Buchwert (At-risk)'],
    [meur(k.haltewert_total).replace(' Mio.', ' Mio.'), 'Haltewert 30 Tage gesamt']
  ].map(([b, s]) => `<div><b>${b}</b><span>${esc(s)}</span></div>`).join('');
  renderHeat(); renderAmpGroups(); drawMap();
}
function renderHeat(){
  const G = S.groups.map(g => g.group_code);
  const cell = (s, g) => {
    const b = S.bal.find(x => x.station_id === s && x.group_code === g); if (!b) return '<td style="color:var(--mut)">–</td>';
    const c = b.coverage_ratio, u = S.upg.find(x => x.station_id === s && x.group_code === g);
    const bg = c >= 1 ? 'var(--rz)' : c >= 0.6 ? 'var(--gz)' : 'var(--yz)';
    const tip = `${s} · ${g}: ${b.vehicles} Fzg., Prognose ${nf0.format(b.forecast_days)} Tage, Kapazität ${nf0.format(b.capacity_days)} Tage` + (u ? `, ${nf0.format(u.upgrade_rate * 100)} % erzwungene Upgrades` : '');
    return `<td style="background:${bg}" title="${esc(tip)}">${nf2.format(c)}</td>`;
  };
  $('heat').innerHTML = `<tr><th>Station</th>${S.groups.map(g => `<th title="${esc(g.group_name)}">${esc(g.group_code)}</th>`).join('')}</tr>` +
    S.stations.map(s => `<tr><th style="text-align:left">${esc(s.station_id)}</th>${G.map(g => cell(s.station_id, g)).join('')}</tr>`).join('') +
    `<tr><td colspan="${G.length + 1}" class="note" style="text-align:left">${S.groups.map(g => `${esc(g.group_code)} ${esc(g.group_name)}`).join(' · ')}</td></tr>`;
}
function renderAmpGroups(){
  $('ampgroups').innerHTML = S.groups.map(g => {
    const r = S.rec.filter(x => x.group_code === g.group_code), n = r.length || 1;
    const c = a => r.filter(x => x.ampel === a).length;
    const seg = (a, col) => `<i style="width:${c(a) / n * 100}%;background:var(--${col})" title="${a}: ${c(a)}"></i>`;
    return `<div style="display:grid;grid-template-columns:150px 1fr 120px;gap:8px;align-items:center;font-size:13px;margin-bottom:5px">
      <span>${esc(g.group_code)} ${esc(g.group_name)}</span><div class="tl" style="height:14px">${seg('grün','g')}${seg('gelb','y')}${seg('rot','r')}</div>
      <span class="n" style="text-align:right;font-variant-numeric:tabular-nums">${c('grün')} · ${c('gelb')} · ${c('rot')}</span></div>`;
  }).join('');
}
// Schematische Lage (wie ein Liniennetzplan): Städte normiert, Stationen einer Stadt im Kreis
const CITY = {Kiel:[0.50,0.03], 'Lübeck':[0.98,0.14], Hamburg:[0.62,0.36], Bremen:[0.18,0.56], 'Osnabrück':[0.02,0.97], Hannover:[0.66,0.88]};
const FAN = {'HAM-FLH':-90,'HAM-HBF':20,'HAM-ALT':160,'BRE-FLH':90,'BRE-HBF':-90,'HAJ-FLH':-90,'HAN-HBF':90};
function drawMap(){
  const box = $('map');
  const draw = () => {
    const W = box.clientWidth, H = box.clientHeight; if (!W) return;
    const narrow = W < 520, L = narrow ? 30 : 60, Rr = narrow ? 105 : 150, T = 82, B = 46, fanR = narrow ? 22 : Math.max(26, Math.min(36, W / 20));
    const C = c => [L + CITY[c][0] * (W - L - Rr), T + CITY[c][1] * (H - T - B)];
    const P = st => { let [x, y] = C(st.city); if (FAN[st.station_id] != null){ const a = FAN[st.station_id] * Math.PI / 180; x += Math.cos(a) * fanR; y += Math.sin(a) * fanR; } return [x, y]; };
    const agg = {};
    const G = $('map-gr').value;
    for (const b of S.bal.filter(x => !G || x.group_code === G)){ const a = agg[b.station_id] ||= {v:0, f:0, c:0}; a.v += b.vehicles; a.f += b.forecast_days; a.c += b.capacity_days; }
    const arrows = {};
    for (const t of S.tr.filter(x => !G || x.group_code === G)){ const key = t.station_id + '>' + t.to_station; arrows[key] = (arrows[key] || 0) + 1; }
    let arr = '';
    let svg = `<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0L10,5L0,10z" fill="var(--co2)"/></marker></defs>`;
    for (const [key, n] of Object.entries(arrows)){
      const [a, b] = key.split('>'); const A = P(S.stations.find(x => x.station_id === a)), B = P(S.stations.find(x => x.station_id === b));
      const mx = (A[0] + B[0]) / 2 + (B[1] - A[1]) * 0.35, my = (A[1] + B[1]) / 2 - (B[0] - A[0]) * 0.35;
      arr += `<path d="M${A[0]},${A[1]} Q${mx},${my} ${B[0]},${B[1]}" fill="none" stroke="var(--co2)" stroke-width="3" marker-end="url(#ah)"/><text x="${Math.min(A[0], B[0]) - 46}" y="${(A[1] + B[1]) / 2 - 14}" font-size="13" font-weight="700" fill="var(--co2)" text-anchor="end">${n} Transfer${n > 1 ? 's' : ''}</text>`;
    }
    for (const c of Object.keys(CITY)){ const n = S.stations.filter(x => x.city === c).length; const [x, y] = C(c); if (n > 1) svg += `<circle cx="${x}" cy="${y}" r="${fanR + 30}" fill="var(--zone)" stroke="var(--line)"/>`; svg += `<text x="${x}" y="${y + (n > 1 ? fanR + 46 : 34)}" font-size="12.5" text-anchor="middle" fill="var(--mut)">${esc(c)}</text>`; }
    for (const st of S.stations){
      const a = agg[st.station_id] || {v:0, f:0, c:1}; const [x, y] = P(st); const cov = a.f / a.c;
      const r = 5 + Math.sqrt(a.v) * 1.45; const col = {r:'var(--r)', g:'var(--g)', y:'var(--y)'}[covClass(cov)];
      const ang = FAN[st.station_id], side = ang == null || Math.cos(ang * Math.PI / 180) > -0.3 ? 1 : -1;
      const tx = x + side * (r + 6), ty = y + 4, anc = side > 0 ? 'start' : 'end';
      svg += `<circle cx="${x}" cy="${y}" r="${r}" fill="${col}" fill-opacity=".85" stroke="var(--bg)" stroke-width="1.5"><title>${esc(st.station_name)}: ${a.v} Fahrzeuge, Abdeckung ${nf2.format(cov)}</title></circle>`;
      svg += `<text x="${tx}" y="${ty}" font-size="13" text-anchor="${anc}" fill="var(--ink)"><tspan font-weight="600">${esc(st.station_id)}</tspan> ${nf2.format(cov)}</text>`;
    }
    svg += arr;
    svg += `<g font-size="12.5" fill="var(--mut)"><circle cx="16" cy="18" r="6" fill="var(--r)"/><text x="28" y="22">≥ 1,00 Engpass</text><circle cx="16" cy="38" r="6" fill="var(--g)"/><text x="28" y="42">0,60–0,99 ausgeglichen</text><circle cx="16" cy="58" r="6" fill="var(--y)"/><text x="28" y="62">&lt; 0,60 Überbestand</text></g>`;
    box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Schematische Karte der Stationen mit Abdeckung und Transfers">${svg}</svg>`;
  };
  if (!S.mapRO){ S.mapRO = new ResizeObserver(draw); S.mapRO.observe(box); $('map-gr').addEventListener('change', draw); $('map-gr').innerHTML = '<option value="">Alle Gruppen</option>' + S.groups.map(g => `<option value="${esc(g.group_code)}">${esc(g.group_code)} ${esc(g.group_name)}</option>`).join(''); $('map-gr').value = 'B'; }
  draw();
}

/* ---------- Empfehlungen ---------- */
const COLS = [
  ['vehicle_id','Fahrzeug'],['group_code','Gr.'],['station_id','Station'],['contract_type','Vertrag'],
  ['age_months','Alter (M)','n'],['odometer_km','km','n'],['value_now','Wert heute','n'],['haltewert','Haltewert 30 T','n'],
  ['ampel','Ampel'],['action','Empfehlung'],['reason','Begründung','hide-s']
];
function filtered(){
  const a = $('f-amp').value, ac = $('f-act').value, st = $('f-st').value, gr = $('f-gr').value, ct = $('f-ct').value, qq = $('f-q').value.trim().toUpperCase();
  let r = S.rec.filter(x => (!a || x.ampel === a) && (!ac || (ac === 'Transfer' ? x.action.startsWith('Transfer') : x.action === ac)) && (!st || x.station_id === st) && (!gr || x.group_code === gr) && (!ct || x.contract_type === ct) && (!qq || x.vehicle_id.includes(qq)));
  const {k, d} = S.sort;
  r.sort((x, y) => (x[k] < y[k] ? -1 : x[k] > y[k] ? 1 : 0) * d);
  return r;
}
function renderRecs(){
  const r = filtered(), per = 50, pages = Math.max(1, Math.ceil(r.length / per));
  S.page = Math.min(S.page, pages - 1);
  const rows = r.slice(S.page * per, S.page * per + per);
  const fmt = (c, x) => c === 'odometer_km' || c === 'age_months' ? nf0.format(x[c]) : c === 'value_now' ? (x.contract_type === 'Leasing' ? '–' : eur(x[c])) : c === 'haltewert' ? seur(x[c]) : c === 'ampel' ? amp(x[c]) : esc(x[c]);
  $('rectab').innerHTML = `<tr>${COLS.map(([c, t, cl]) => `<th class="${cl || ''}" data-k="${c}" style="cursor:pointer">${t}${S.sort.k === c ? (S.sort.d > 0 ? ' ▲' : ' ▼') : ''}</th>`).join('')}</tr>` +
    rows.map(x => `<tr class="click" data-id="${esc(x.vehicle_id)}">${COLS.map(([c, , cl]) => `<td class="${cl || ''}">${fmt(c, x)}</td>`).join('')}</tr>`).join('');
  $('pg-info').textContent = `${nf0.format(r.length)} Fahrzeuge · Seite ${S.page + 1} von ${pages}`;
}

/* ---------- Wochenliste ---------- */
function renderWeek(){
  const sale = S.def.filter(d => d.channel === 'Verkauf'), ret = S.def.filter(d => d.channel === 'Rückgabe');
  const saleW = sale.filter(d => d.slot === 'Diese Woche'), retW = ret.filter(d => d.slot === 'Diese Woche');
  const freed = [...saleW, ...retW].reduce((a, d) => a + (d.value_now || 0), 0);
  $('wl-lead').textContent = `Aussteuerungsrunde: ${saleW.length} Verkäufe, ${retW.length} Rückgaben, ${S.tr.length} Transfers`;
  $('wl-kpis').innerHTML = [
    [`${saleW.length} / ${S.P.rm_capacity}`, 'Verkäufe / Remarketing-Kapazität'],
    [String(sale.length - saleW.length), 'Verkäufe in der Warteschlange'],
    [String(retW.length), 'Rückgaben diese Woche'],
    [String(ret.length - retW.length), 'Rückgaben nächste 2 Wochen'],
    [String(S.tr.length), 'Transfers'],
    [meur(freed), 'freigesetztes Kapital diese Woche']
  ].map(([b, s]) => `<div><b>${esc(b)}</b><span>${esc(s)}</span></div>`).join('');
  $('wl-cap').textContent = `Sortiert nach Haltewert (am negativsten zuerst). Kapazität ${S.P.rm_capacity} Fahrzeuge pro Woche; zwei Wochen in Folge rot (Bestätigungsregel).`;
  const row = d => `<tr class="click" data-id="${esc(d.vehicle_id)}"><td>${esc(d.vehicle_id)}</td><td>${esc(d.group_code)}</td><td>${esc(d.station_id)}</td><td class="n">${seur(d.haltewert)}</td><td class="n">${eur(d.value_now)}</td><td><span class="chip">${esc(d.slot)}</span></td></tr>`;
  $('wl-sale').innerHTML = `<tr><th>Fahrzeug</th><th>Gr.</th><th>Station</th><th class="n">Haltewert</th><th class="n">Marktwert</th><th>Slot</th></tr>` + (sale.map(row).join('') || '<tr><td colspan="6">Keine Verkäufe vorgeschlagen.</td></tr>');
  $('wl-tr').innerHTML = `<tr><th>Fahrzeug</th><th>Gr.</th><th>Von → nach</th><th class="n">Haltewert</th><th class="n">Vorteil</th></tr>` + (S.tr.map(t => `<tr class="click" data-id="${esc(t.vehicle_id)}"><td>${esc(t.vehicle_id)}</td><td>${esc(t.group_code)}</td><td>${esc(t.station_id)} → ${esc(t.to_station)}</td><td class="n">${seur(t.haltewert)}</td><td class="n">${seur(t.transfer_gain)}</td></tr>`).join('') || '<tr><td colspan="5">Keine Transfers.</td></tr>');
  const retShow = S.allRet ? ret : retW;
  $('wl-more').textContent = S.allRet ? 'Nur diese Woche anzeigen' : `Alle ${ret.length} Rückgaben anzeigen (inkl. nächste 2 Wochen)`;
  $('wl-ret').innerHTML = `<tr><th>Fahrzeug</th><th>Gr.</th><th>Station</th><th>Vertrag</th><th>Empfehlung</th><th class="n">fällig in</th><th>Slot</th></tr>` +
    retShow.map(d => `<tr class="click" data-id="${esc(d.vehicle_id)}"><td>${esc(d.vehicle_id)}</td><td>${esc(d.group_code)}</td><td>${esc(d.station_id)}</td><td>${esc(d.contract_type)}</td><td>${esc(d.action)}</td><td class="n">${d.due_days == null ? '–' : nf0.format(d.due_days) + ' T'}</td><td><span class="chip">${esc(d.slot)}</span></td></tr>`).join('');
}
function weekCSV(){
  const lines = [['vehicle_id','kanal','slot','empfehlung','station','gruppe','vertrag','haltewert_eur','wert_heute_eur']];
  for (const d of S.def) lines.push([d.vehicle_id, d.channel, d.slot, d.action, d.station_id, d.group_code, d.contract_type, Math.round(d.haltewert), Math.round(d.value_now || 0)]);
  for (const t of S.tr) lines.push([t.vehicle_id, 'Transfer', 'Diese Woche', t.action, t.station_id, t.group_code, t.contract_type, Math.round(t.haltewert), Math.round(t.value_now || 0)]);
  return lines.map(l => l.map(x => /[",;]/.test(String(x)) ? '"' + String(x).replace(/"/g,'""') + '"' : x).join(',')).join('\n');
}
function download(name, text){
  try { const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([text], {type:'text/csv'})); a.download = name; document.body.appendChild(a); a.click(); a.remove(); } catch (e) {}
}

/* ---------- Fahrzeugakte ---------- */
function showVehicle(id){
  $('fz-id').value = id;
  const v = S.recById[id];
  if (!v){ $('fz-body').innerHTML = `<p class="note">Fahrzeug ${esc(id)} nicht gefunden.</p>`; return; }
  const P = S.P;
  const rentals = q(`SELECT pickup_date, return_date, rental_days, km_driven, net_revenue_eur, booked_group, assigned_group, upgrade_flag FROM rental_contracts WHERE vehicle_id = '${id.replace(/'/g,"''")}' ORDER BY pickup_date`);
  const ws = q(`SELECT * FROM workshop_orders WHERE vehicle_id = '${id.replace(/'/g,"''")}' ORDER BY opened_date DESC`);
  const dm = q(`SELECT * FROM damage_cases WHERE vehicle_id = '${id.replace(/'/g,"''")}' ORDER BY reported_date DESC`);
  const curve = q(`SELECT age_months, value_at_ref_km_eur, ref_km FROM residual_curves WHERE model_key = '${v.model_key}' ORDER BY age_months`);
  const hw = v.haltewert, parts = [['Deckungsbeitrag', v.contribution, 'g'], ['Wertverlust', -v.value_loss, 'r'], ['Werkstatt und Schaden', -v.exp_costs, 'r'], ['Kapitalkosten', -v.capital_cost, 'r']];
  if (v.transfer_gain != null && v.action.startsWith('Transfer')) parts.push(['Transfervorteil nach ' + v.to_station, v.transfer_gain, 'g']);
  const mx = Math.max(...parts.map(p => Math.abs(p[1])), Math.abs(hw), 1);
  const wf = parts.map(([l, x, c]) => `<span>${esc(l)}</span><div class="bar"><i style="left:${x >= 0 ? 50 : 50 - Math.abs(x) / mx * 50}%;width:${Math.abs(x) / mx * 50}%;background:var(--${c})"></i></div><span class="v">${seur(x)}</span>`).join('') +
    `<span><b>= Haltewert 30 Tage</b></span><div class="bar"><i style="left:${hw >= 0 ? 50 : 50 - Math.abs(hw) / mx * 50}%;width:${Math.abs(hw) / mx * 50}%;background:var(--co2)"></i></div><span class="v">${seur(hw)}</span>` +
    (v.action.startsWith('Transfer') ? `<span><b>= mit Transfer</b></span><div class="bar"><i style="left:50%;width:${Math.abs(hw + v.transfer_gain) / mx * 50}%;background:var(--g)"></i></div><span class="v">${seur(hw + v.transfer_gain)}</span>` : '');
  const valSrc = v.contract_type === 'At-risk' ? 'residual_curves × Marktindex (remarketing_sales), Kilometerkorrektur, Schwelle → v_value' : v.contract_type === 'Buyback' ? 'buyback_contracts.buyback_price_eur − Mehrkilometer × excess_km_fee_eur → v_haltewert' : 'lease_contracts: nur Mehrkilometer (Rate fix) → v_haltewert';
  const prov = [
    ['Erwartete Miettage', nf1.format(v.expected_days), `Prognose Station × Kapazitätsanteil; Abdeckung ${nf2.format(v.coverage_ratio)}`, 'reservations_on_books → v_demand_forecast → v_expected_days'],
    ['Deckungsbeitrag je Miettag', eur(v.rev_day - v.cost_day), `${eur(v.rev_day)} Erlös − ${eur(v.cost_day)} Betriebskosten`, 'vehicle_groups.avg_revenue_per_day_eur, usage_cost_per_day_eur'],
    ['Kilometer heute', nf0.format(v.odometer_km) + ' km', 'Stand ' + v.odometer_date, 'telematics_odometer.odometer_km → v_odometer_latest'],
    ['Kilometer in 30 Tagen', nf0.format(v.km_next) + ' km', `+ ${nf1.format(v.expected_days)} Tage × ${nf0.format(v.km_day)} km`, 'vehicle_groups.avg_km_per_rental_day → v_value'],
    ['Wert heute', v.contract_type === 'Leasing' ? '–' : eur(v.value_now), v.contract_type === 'At-risk' ? `Marktindex Gruppe ${nf2.format(v.market_index)}` : v.contract_type, valSrc],
    ['Wert in 30 Tagen', v.contract_type === 'Leasing' ? seur(v.value_next) : eur(v.value_next), 'Alter + 1 Monat, Kilometer in 30 Tagen', valSrc],
    ['Werkstatt und Schaden', eur(v.exp_costs), 'Ø je Fahrzeug und Monat, Gruppe und Altersband', 'workshop_orders.cost_eur, damage_cases → v_cost_rates'],
    ['Kapitalkosten', eur(v.capital_cost), `Wert × ${nf1.format(P.fin_rate * 100)} % ÷ 12`, 'parameters.financing_rate_pa'],
    ['Buchwert (nur Information)', eur(v.book_value_eur), 'nicht entscheidungsrelevant', 'book_values.book_value_eur']
  ];
  const lim = v.contract_type === 'At-risk' ? [v.threshold_km, 'Schwelle ' + nf0.format(v.threshold_km) + ' km (−' + nf0.format(v.threshold_drop_eur) + ' €)'] : v.contract_type === 'Buyback' ? [v.bb_km_limit, 'Grenze Buyback ' + nf0.format(v.bb_km_limit) + ' km'] : [v.lease_km_limit, 'Grenze Leasing ' + nf0.format(v.lease_km_limit) + ' km'];
  const kmMax = Math.max(lim[0], v.km_next) * 1.12, pc = x => (x / kmMax * 100).toFixed(2) + '%';
  const start = new Date(P.cutoff); start.setDate(start.getDate() - 90);
  const dayPos = d => Math.max(0, Math.min(100, (new Date(d) - start) / 864e5 / 90 * 100));
  const tl = rentals.map(r => `<i style="position:absolute;left:${dayPos(r.pickup_date)}%;width:${Math.max(0.6, dayPos(r.return_date) - dayPos(r.pickup_date))}%;top:0;bottom:0;background:var(--co2)" title="${esc(r.pickup_date)} – ${esc(r.return_date)}"></i>`).join('') +
    ws.filter(w => w.opened_date >= start.toISOString().slice(0, 10)).map(w => `<i style="position:absolute;left:${dayPos(w.opened_date)}%;width:${Math.max(0.6, dayPos(w.planned_ready_date) - dayPos(w.opened_date))}%;top:0;bottom:0;background:var(--y)" title="Werkstatt ${esc(w.opened_date)}"></i>`).join('');
  const d90 = rentals.filter(r => r.return_date > start.toISOString().slice(0, 10)).reduce((a, r) => a + r.rental_days, 0);
  const facts = [['Modell', v.model_description], ['Hersteller', v.manufacturer], ['Gruppe', v.group_code + ' ' + v.group_name], ['Station', v.station_name], ['Vertrag', v.contract_type], ['Einflottung', v.infleet_date], ['Alter', v.age_months + ' Monate'], ['Status heute', v.status_today + (v.rented_until ? ' bis ' + v.rented_until : v.planned_ready_date ? ' bis ' + v.planned_ready_date : '')]];
  if (v.contract_type === 'Buyback') facts.push(['Rückgabefenster', v.return_window_start + ' bis ' + v.return_window_end]);
  if (v.contract_type === 'Leasing') facts.push(['Leasingende', v.lease_end]);
  $('fz-body').innerHTML = `
  <div class="rec ${esc(v.ampel)}">${amp(v.ampel)} <span class="note">Vorwoche: ${esc(v.ampel_prev || '–')}</span>
    <h2>${esc(v.vehicle_id)} · ${esc(v.action)}</h2><div>${esc(v.reason)}</div></div>
  <div class="two">
    <div class="panel"><h2>Haltewert der nächsten 30 Tage</h2><p class="cap">Was sich ändert, wenn das Fahrzeug 30 Tage länger bleibt.</p><div class="wf">${wf}</div></div>
    <div class="panel"><h2>Fahrzeug</h2><div class="card" style="border:0;padding:0"><div class="kv">${facts.map(([a, b]) => `<span>${esc(a)}</span><span>${esc(b)}</span>`).join('')}</div></div></div>
  </div>
  <div class="panel" style="margin-top:14px"><h2>Herkunft der Zahlen</h2><p class="cap">Jede Größe mit Rechnung und Quelle (Datei.Spalte → SQL-View).</p>
    <div class="scroll"><table><tr><th>Größe</th><th class="n">Wert</th><th>Rechnung</th><th class="hide-s">Quelle</th></tr>${prov.map(p => `<tr><td>${esc(p[0])}</td><td class="n">${esc(p[1])}</td><td>${esc(p[2])}</td><td class="hide-s src mono">${esc(p[3])}</td></tr>`).join('')}</table></div></div>
  <div class="two" style="margin-top:14px">
    <div class="panel"><h2>Kilometer und Grenzen</h2>
      <div class="kmbar"><div class="f" style="width:${pc(v.odometer_km)}"></div><div class="p" style="left:${pc(v.odometer_km)};width:${pc(Math.max(0, v.km_next - v.odometer_km))}"></div>
        <div class="m" style="left:${pc(lim[0])}"><span style="${lim[0] / kmMax > 0.6 ? 'left:auto;right:4px' : ''}">${esc(lim[1])}</span></div>
        <span class="lab" style="left:0">heute ${nf0.format(v.odometer_km)} km</span><span class="lab" style="right:0">in 30 Tagen ${nf0.format(v.km_next)} km</span></div>
      <p style="margin:0">${lim[0] - v.odometer_km > 0 ? `Noch ${nf0.format(lim[0] - v.odometer_km)} km bis zur Grenze, bei ${nf0.format(v.km_day)} km je Miettag ca. ${nf0.format((lim[0] - v.odometer_km) / v.km_day)} Miettage.` : `Grenze bereits um ${nf0.format(v.odometer_km - lim[0])} km überschritten.`}</p>
      <p class="note">${v.contract_type === 'At-risk' ? 'Über der Schwelle zahlt der Gebrauchtwagenmarkt deutlich weniger (Restwertkurve).' : 'Mehrkilometer werden bei der Rückgabe belastet (Vertrag).'}</p>
    </div>
    <div class="panel"><h2>Wertkurve (${esc(v.model_key)})</h2><div class="fig" id="vcurve" style="min-height:200px"></div><p class="cap">Linie: Restwertkurve × Marktindex bei Referenz-km. Punkte: Wert heute und in 30 Tagen. Raute: Buchwert.</p></div>
  </div>
  <div class="panel" style="margin-top:14px"><h2>Letzte 90 Tage</h2><p class="cap">${rentals.length} Mietverträge · ${nf0.format(d90)} Miettage · blau = vermietet, gelb = Werkstatt</p>
    <div class="tl" style="position:relative;height:26px">${tl}</div>
    <div class="two" style="margin-top:10px">
      <div class="scroll"><table><tr><th>Werkstatt</th><th>Grund</th><th>Status</th><th class="n">Kosten</th></tr>${ws.slice(0, 6).map(w => `<tr><td>${esc(w.opened_date)}</td><td>${esc(w.reason)}</td><td>${esc(w.status)}</td><td class="n">${eur(w.cost_eur)}</td></tr>`).join('') || '<tr><td colspan="4">Keine Aufträge.</td></tr>'}</table></div>
      <div class="scroll"><table><tr><th>Schaden</th><th class="n">Betrag</th><th class="n">Erstattet</th><th>Status</th></tr>${dm.slice(0, 6).map(d => `<tr><td>${esc(d.reported_date)}</td><td class="n">${eur(d.damage_amount_eur)}</td><td class="n">${eur(d.recovered_eur)}</td><td>${esc(d.status)}</td></tr>`).join('') || '<tr><td colspan="4">Keine Schadenfälle.</td></tr>'}</table></div>
    </div></div>`;
  drawCurve(v, curve);
}
function drawCurve(v, curve){
  const box = $('vcurve'); const W = box.clientWidth, H = box.clientHeight; if (!W) return;
  const pts = curve.map(c => [c.age_months, c.value_at_ref_km_eur * v.market_index]);
  const ys = pts.map(p => p[1]).concat([v.value_now || 0, v.book_value_eur || 0]).filter(x => x > 0);
  const y0 = Math.min(...ys) * 0.95, y1 = Math.max(...ys) * 1.04, L = 56, R = 24, T = 14, B = 26;
  const X = a => L + a / 24 * (W - L - R), Y = val => T + (1 - (val - y0) / (y1 - y0)) * (H - T - B);
  let s = '';
  for (let i = 0; i <= 3; i++){ const val = y0 + (y1 - y0) * i / 3; s += `<line x1="${L}" x2="${W - R}" y1="${Y(val)}" y2="${Y(val)}" stroke="var(--line)"/><text x="${L - 6}" y="${Y(val) + 4}" font-size="12" text-anchor="end" fill="var(--mut)">${nf0.format(Math.round(val / 1000))}k</text>`; }
  for (const a of [0, 6, 12, 18, 24]) s += `<text x="${X(a)}" y="${H - 6}" font-size="12" text-anchor="middle" fill="var(--mut)">${a} M</text>`;
  s += `<polyline fill="none" stroke="var(--co2)" stroke-width="2" points="${pts.map(p => X(p[0]) + ',' + Y(p[1])).join(' ')}"/>`;
  if (v.contract_type !== 'Leasing'){
    s += `<circle cx="${X(v.age_months)}" cy="${Y(v.value_now)}" r="5" fill="var(--ink)"/><circle cx="${X(v.age_months + 1)}" cy="${Y(v.value_next)}" r="5" fill="var(--r)"/>`;
  }
  if (v.book_value_eur > 0 && v.contract_type !== 'Leasing') s += `<path d="M${X(v.age_months)},${Y(v.book_value_eur) - 6}l6,6l-6,6l-6,-6z" fill="var(--y)"/>`;
  box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Wertkurve">${s}</svg>`;
}

/* ---------- Datenquellen ---------- */
function renderSources(){
  const layer = f => ({'10_base':'Basis','20_demand':'Nachfrage','30_value':'Wert','40_decision':'Entscheidung'})[f.replace('sql/','').replace('.sql','')];
  const byLayer = {}; for (const v of S.views) (byLayer[layer(v.file)] ||= []).push(v.name);
  const used = t => S.views.filter(v => new RegExp('\\b' + t + '\\b').test(v.sql)).map(v => v.name);
  $('lineage').innerHTML = `
    <div class="col" style="grid-column:span 2"><h3>Herkunftskette: Quellsystem → Export → SQL-Views</h3><div class="scroll"><table><tr><th>Quellsystem</th><th>Export (Tabelle)</th><th class="n">Zeilen</th><th>Takt</th><th>verwendet in</th></tr>
      ${SOURCES.map(s => `<tr><td>${esc(s.sys)}</td><td class="mono">${esc(s.file)}</td><td class="n">${nf0.format(s.n)}</td><td>${esc(s.cad)}</td><td class="mono" style="font-size:12px">${used(s.file.replace('.csv','')).map(esc).join(', ') || '–'}</td></tr>`).join('')}</table></div></div>
    <div class="col"><h3>SQL-Modell (Views)</h3>${Object.entries(byLayer).map(([l, vs]) => `<div class="box"><b>${esc(l)}</b><span class="mono">${vs.map(esc).join('<br>')}</span></div>`).join('')}</div>
    <div class="col"><h3>Ergebnis</h3><div class="box"><b>Empfehlung je Fahrzeug</b>v_recommendation · ${nf0.format(S.rec.length)} Fahrzeuge</div><div class="box"><b>Wochenliste</b>v_defleet_list · ${S.def.length} Positionen + ${S.tr.length} Transfers</div><div class="box"><b>Übersicht Region</b>v_region_kpi, v_station_balance, v_upgrades_30</div><div class="box"><b>In Produktion</b>Gleiche Views im Data Warehouse, nächtlicher Ladelauf, Ergebnis an BI-Werkzeug und Remarketing.</div></div>`;
  $('srcs').innerHTML = SOURCES.map((s, i) => {
    const ok = s.dup === 0 && s.nulls === 0 && !s.orphans && s.schemaOk;
    return `<div class="card"><h3>${esc(s.exp)}</h3>
      <div class="kv"><span>System</span><span>${esc(s.sys)}</span><span>Datei</span><span class="mono">${esc(s.file)}${S.replaced[s.file] ? ' <span class="chip">ersetzt: ' + esc(S.replaced[s.file]) + '</span>' : ''}</span>
      <span>Umfang</span><span>${nf0.format(s.n)} Zeilen · ${s.head.length} Spalten</span><span>Aktualisierung</span><span>${esc(s.cad)}</span><span>Verantwortlich</span><span>${esc(s.owner)}</span>
      <span>Prüfungen</span><span class="${ok ? 'ok' : 'warn'}">${ok ? 'bestanden' : 'Auffälligkeiten'}: Schlüssel doppelt ${s.dup}, leer ${s.nulls}${s.orphans != null ? ', unbekannte Fahrzeuge ' + s.orphans : ''}${s.schemaOk ? '' : ', Spalten fehlen'}</span></div>
      <div class="btns"><button data-a="pv" data-i="${i}">Vorschau</button><button data-a="dl" data-i="${i}">Herunterladen</button><button data-a="up" data-i="${i}">Ersetzen …</button>${S.replaced[s.file] ? `<button data-a="rs" data-i="${i}">Original</button>` : ''}</div></div>`;
  }).join('');
}
function preview(i){
  const s = SOURCES[i], t = s.file.replace('.csv',''); const r = q(`SELECT * FROM "${t}" LIMIT 12`);
  const p = $('preview'); p.hidden = false;
  p.innerHTML = `<h2>Vorschau ${esc(s.file)}</h2><p class="cap">${esc(s.sys)} · erste 12 von ${nf0.format(s.n)} Zeilen</p><div class="scroll"><table><tr>${s.head.map(h => `<th>${esc(h)}</th>`).join('')}</tr>${r.map(x => `<tr>${s.head.map(h => `<td>${esc(x[h])}</td>`).join('')}</tr>`).join('')}</table></div>`;
  p.scrollIntoView({behavior:'smooth', block:'start'});
}
let upIdx = null;
async function replaceFile(file){
  const s = SOURCES[upIdx]; const text = await file.text(); const head = parseCSV(text.split('\n')[0] + '\n')[0] || [];
  const missing = s.origHead.filter(h => !head.includes(h));
  if (missing.length){ alertBox(`Die Datei passt nicht zu ${s.file}: es fehlen die Spalten ${missing.join(', ')}.`, true); return; }
  const prev = S.raw[s.file]; S.raw[s.file] = text; S.replaced[s.file] = file.name;
  try { build(); renderAll(); alertBox(`${s.file} ersetzt durch ${file.name}; alle Empfehlungen neu berechnet.`); }
  catch (e){ S.raw[s.file] = prev; delete S.replaced[s.file]; build(); renderAll(); alertBox('Fehler beim Neuberechnen: ' + e.message + '. Original wiederhergestellt.', true); }
}
function alertBox(msg, bad){ const p = $('preview'); p.hidden = false; p.innerHTML = `<p class="${bad ? 'warn' : 'ok'}">${esc(msg)}</p>`; p.scrollIntoView({behavior:'smooth', block:'start'}); }

/* ---------- SQL-Konsole ---------- */
const EX = [
  ['Niedrigster Haltewert (Top 10)', "SELECT vehicle_id, station_id, group_code, contract_type,\n       ROUND(haltewert) AS haltewert, ampel, action\nFROM v_recommendation\nORDER BY haltewert\nLIMIT 10;"],
  ['Herleitung FZ-1042', "SELECT vehicle_id, ROUND(expected_days,1) AS miettage, rev_day - cost_day AS db_je_tag,\n       ROUND(contribution) AS deckungsbeitrag, ROUND(value_now) AS wert_heute,\n       ROUND(value_next) AS wert_30t, ROUND(value_loss) AS wertverlust,\n       ROUND(exp_costs) AS werkstatt_schaden, ROUND(capital_cost) AS kapitalkosten,\n       ROUND(haltewert) AS haltewert\nFROM v_haltewert WHERE vehicle_id = 'FZ-1042';"],
  ['Abdeckung je Station und Gruppe', "SELECT station_id, group_code, vehicles, ROUND(forecast_days) AS prognose_tage,\n       ROUND(capacity_days) AS kapazitaet_tage, ROUND(coverage_ratio, 2) AS abdeckung\nFROM v_station_balance\nORDER BY coverage_ratio DESC;"],
  ['Erzwungene Upgrades (30 Tage)', "SELECT station_id, group_code AS gebuchte_gruppe, rentals_booked, forced_upgrades,\n       ROUND(upgrade_rate * 100, 1) AS quote_prozent\nFROM v_upgrades_30\nORDER BY upgrade_rate DESC;"],
  ['Marktindex aus Verkaufserlösen', "SELECT group_code, sales, ROUND(market_index, 3) AS marktindex\nFROM v_market_index ORDER BY group_code;"],
  ['Wochenliste', "SELECT channel, slot, vehicle_id, action, ROUND(haltewert) AS haltewert\nFROM v_defleet_list\nORDER BY channel, slot, rnk;"],
  ['Rohdaten: Buchungskurve HAM-FLH Kompakt', "SELECT rental_date, lead_time_days, on_books_vehicle_days,\n       ly_on_books_same_lead, ly_final_vehicle_days\nFROM reservations_on_books\nWHERE station_id = 'HAM-FLH' AND group_code = 'B'\nORDER BY rental_date;"]
];
function renderSQL(){
  $('sq-ex').innerHTML = EX.map((e, i) => `<option value="${i}">${esc(e[0])}</option>`).join('');
  if (!$('sq').value) $('sq').value = EX[0][1];
  $('sq-views').innerHTML = `<table>${S.views.map((v, i) => `<tr class="click" data-view="${i}"><td class="mono">${esc(v.name)}</td><td class="note">${esc(v.comment.split('\n')[0])}</td></tr>`).join('')}</table>`;
}
function runSQL(){
  const t0 = performance.now();
  try {
    const res = db.exec($('sq').value); const last = res[res.length - 1];
    if (!last){ $('sq-res').innerHTML = ''; $('sq-msg').textContent = 'Ausgeführt, keine Ergebniszeilen.'; return; }
    const rows = last.values.slice(0, 500);
    $('sq-res').innerHTML = `<tr>${last.columns.map(c => `<th>${esc(c)}</th>`).join('')}</tr>` + rows.map(r => `<tr>${r.map(x => `<td class="${typeof x === 'number' ? 'n' : ''}">${esc(typeof x === 'number' && !Number.isInteger(x) ? nf2.format(x) : x)}</td>`).join('')}</tr>`).join('');
    $('sq-msg').textContent = `${nf0.format(last.values.length)} Zeilen in ${nf0.format(performance.now() - t0)} ms${last.values.length > 500 ? ' (500 angezeigt)' : ''}.`;
  } catch (e){ $('sq-msg').innerHTML = `<span class="warn">${esc(e.message)}</span>`; }
}

/* ---------- Methodik ---------- */
function renderRules(){
  const P = S.P;
  const R = [
    ['R1','Buyback: Rückgabefenster endet in ≤ ' + P.return_alert + ' Tagen','rot','Rückgabe an Hersteller einplanen'],
    ['R2','Leasing: Vertragsende in ≤ ' + P.return_alert + ' Tagen','rot','Leasingrückgabe einplanen'],
    ['R3','Buyback: Kilometergrenze in 30 Tagen überschritten, Fenster offen','rot','Rückgabe vorziehen'],
    ['W1/W2','Buyback/Leasing: Kilometergrenze droht','gelb','Einsatz begrenzen'],
    ['W3','At-risk: Kilometerschwelle in 30 Tagen','gelb','Ausflottung vor Schwelle planen'],
    ['T','Transfervorteil ≥ ' + eur(P.transfer_min) + ' und Kapazitätslücke am Ziel','gelb','Transfer'],
    ['H','Haltewert < ' + eur(P.red_thr) + ' (zweite Woche)','rot','Ausflotten (Verkauf)'],
    ['H','Haltewert ≥ ' + eur(P.green_thr),'grün','Halten']
  ];
  $('rules').innerHTML = `<tr><th>Code</th><th>Bedingung</th><th>Ampel</th><th>Empfehlung</th></tr>` + R.map(r => `<tr><td class="mono">${esc(r[0])}</td><td>${esc(r[1])}</td><td>${amp(r[2])}</td><td>${esc(r[3])}</td></tr>`).join('');
}

/* ---------- Gesamt ---------- */
function fillFilters(){
  const acts = [...new Set(S.rec.map(r => r.action.startsWith('Transfer') ? 'Transfer' : r.action))].sort();
  $('f-act').innerHTML = '<option value="">Alle</option>' + acts.map(a => `<option>${esc(a)}</option>`).join('');
  $('f-st').innerHTML = '<option value="">Alle</option>' + S.stations.map(s => `<option>${esc(s.station_id)}</option>`).join('');
  $('f-gr').innerHTML = '<option value="">Alle</option>' + S.groups.map(g => `<option value="${esc(g.group_code)}">${esc(g.group_code)} ${esc(g.group_name)}</option>`).join('');
  const ex = ['Ausflotten (Verkauf)','Rückgabe an Hersteller einplanen','Ausflottung vor Kilometerschwelle planen'].map(a => (S.rec.find(r => r.action === a) || {}).vehicle_id).filter(Boolean);
  $('fz-ex').innerHTML = ex.map(id => `<a href="#${id.toLowerCase()}">${esc(id)}</a>`).join(', ');
}
function renderAll(){ fillFilters(); renderOverview(); renderRecs(); renderWeek(); renderSources(); renderSQL(); renderRules(); route(); }

function wire(){
  window.addEventListener('hashchange', route);
  ['f-amp','f-act','f-st','f-gr','f-ct'].forEach(id => $(id).addEventListener('change', () => { S.page = 0; renderRecs(); }));
  $('f-q').addEventListener('input', () => { S.page = 0; renderRecs(); });
  $('pg-prev').addEventListener('click', () => { S.page = Math.max(0, S.page - 1); renderRecs(); });
  $('pg-next').addEventListener('click', () => { S.page++; renderRecs(); });
  $('rectab').addEventListener('click', e => {
    const th = e.target.closest('th'); if (th){ const k = th.dataset.k; S.sort = {k, d: S.sort.k === k ? -S.sort.d : 1}; renderRecs(); return; }
    const tr = e.target.closest('tr[data-id]'); if (tr) location.hash = tr.dataset.id.toLowerCase();
  });
  for (const id of ['wl-sale','wl-tr','wl-ret']) $(id).addEventListener('click', e => { const tr = e.target.closest('tr[data-id]'); if (tr) location.hash = tr.dataset.id.toLowerCase(); });
  $('fz-go').addEventListener('click', () => { location.hash = $('fz-id').value.trim().toLowerCase(); });
  $('fz-id').addEventListener('keydown', e => { if (e.key === 'Enter') $('fz-go').click(); });
  $('wl-more').addEventListener('click', () => { S.allRet = !S.allRet; renderWeek(); });
  $('wl-dl').addEventListener('click', () => { const c = weekCSV(); download('aussteuerungsliste.csv', c); const p = $('wl-csv'); p.hidden = false; p.textContent = c; });
  $('srcs').addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return; const i = +b.dataset.i, s = SOURCES[i];
    if (b.dataset.a === 'pv') preview(i);
    if (b.dataset.a === 'dl') download(s.file, S.raw[s.file]);
    if (b.dataset.a === 'up'){ upIdx = i; $('upl').value = ''; $('upl').click(); }
    if (b.dataset.a === 'rs'){ S.raw[s.file] = S.orig[s.file]; delete S.replaced[s.file]; build(); renderAll(); alertBox(`${s.file}: Original wiederhergestellt.`); }
  });
  $('upl').addEventListener('change', e => { const f = e.target.files[0]; if (f) replaceFile(f); });
  $('sq-ex').addEventListener('change', e => { $('sq').value = EX[+e.target.value][1]; runSQL(); });
  $('sq-run').addEventListener('click', runSQL);
  $('sq-views').addEventListener('click', e => { const tr = e.target.closest('tr[data-view]'); if (!tr) return; const v = S.views[+tr.dataset.view]; const p = $('sq-def'); p.hidden = false; p.innerHTML = `<h2 class="mono">${esc(v.name)}</h2><p class="cap">${esc(v.file)} · ${esc(v.comment)}</p><pre>${esc(v.sql)}</pre>`; });
}

(async () => {
  try {
    wire();
    await loadEngine();
    await fetchAll();
    $('prog').textContent = '(Pipeline wird berechnet …)';
    await new Promise(r => setTimeout(r, 20));
    build();
    $('loading').hidden = true;
    renderAll();
    runSQL();
  } catch (e){
    $('loading').innerHTML = `<span class="warn">Fehler beim Laden: ${esc(e.message)}</span>`;
    console.error(e);
  }
})();
}
