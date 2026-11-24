#!/usr/bin/env python3
"""Creates markt_src.html, store_src.html, tesla_src.html from the Europcar view template."""
import pathlib
here = pathlib.Path(__file__).parent
tpl = (here / 'europcar_src.html').read_text(encoding='utf-8')
head, _ = tpl.split('window.VIEW={steps:[', 1)
head = head.replace('keine Kenntnis interner Europcar-Systeme', 'keine Kenntnis interner Tesla-Prozesse')
assert 'Europcar' not in head.replace('<title>Mein Beitrag bei Europcar</title>', ''), 'template'
tail = '\n]};\n</script>\n<script>/*ENGINE_JS*/</script>\n</body>\n</html>\n'

EXTRA_CSS = """
.kpis{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin:6px 0 18px}
@media (max-width:860px){.kpis{grid-template-columns:repeat(2,minmax(0,1fr))}}
.kpi{border:1px solid var(--line);border-top:3px solid var(--ec);border-radius:12px;padding:14px 16px;background:var(--panel)}
.kpi b{display:block;font-family:"JetBrains Mono",monospace;font-size:1.7rem;font-weight:700;letter-spacing:-.02em;line-height:1.15}
.kpi span{display:block;font-size:.8rem;color:var(--quiet);margin-top:2px}
.kpi i{font-style:normal;font-family:"JetBrains Mono",monospace;font-size:.78rem;font-weight:700;color:var(--flow)}
.kpi.ink{border-top-color:var(--ink)}
.src{font-size:.72rem;color:var(--quiet);margin-top:10px}
.cols2{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:16px}
@media (max-width:860px){.cols2{grid-template-columns:1fr}}
.wave{display:grid;grid-template-columns:repeat(10,minmax(0,1fr));gap:10px;align-items:end;height:300px;border-bottom:1.5px solid var(--ink);padding-top:26px}
.wave .c{display:flex;flex-direction:column;justify-content:flex-end;align-items:center;height:100%}
.wave .v{font-family:"JetBrains Mono",monospace;font-size:.72rem;font-weight:700;margin-bottom:4px;white-space:nowrap}
.wave .bar{width:100%;max-width:54px;border-radius:4px 4px 0 0;background:color-mix(in srgb,var(--ec) 45%,var(--panel));transform-origin:bottom;animation:grow .7s cubic-bezier(.2,.7,.2,1) both}
.wave .c.q .bar{background:var(--ec)}
.wave .c.d .bar{background:repeating-linear-gradient(135deg,color-mix(in srgb,var(--ec) 35%,var(--panel)) 0 5px,var(--panel) 5px 9px);border:1px dashed color-mix(in srgb,var(--ec) 60%,var(--panel))}
.wave .c.q .v{color:var(--ec)}
.mlab{display:grid;grid-template-columns:repeat(10,minmax(0,1fr));gap:10px;text-align:center;font-size:.74rem;color:var(--quiet);padding-top:6px}
.mlab .q{color:var(--ink);font-weight:700}
@keyframes grow{from{transform:scaleY(0)}to{transform:scaleY(1)}}
@keyframes growx{from{transform:scaleX(0)}to{transform:scaleX(1)}}
.hb{display:grid;grid-template-columns:6.5em minmax(0,1fr) 5em;gap:9px 12px;align-items:center;font-size:.86rem}
.hb .tr{height:16px;background:var(--soft);border-radius:4px;overflow:hidden}
.hb .f{height:100%;background:var(--dim);border-radius:4px;transform-origin:left;animation:growx .7s cubic-bezier(.2,.7,.2,1) both}
.hb .f.t{background:var(--ec)}.hb .f.b{background:var(--gate)}
.hb .val{font-family:"JetBrains Mono",monospace;font-size:.78rem;text-align:right}
.hb .me{font-weight:700}
.hb .sep{grid-column:1/-1;border-top:1px dashed var(--line);padding-top:6px;font-size:.7rem;font-weight:700;text-transform:uppercase;letter-spacing:.08em;color:var(--quiet)}
.split{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.split .s{border-radius:12px;padding:14px 16px;background:var(--soft)}
.split .s b{display:block;font-family:"JetBrains Mono",monospace;font-size:1.45rem;letter-spacing:-.02em}
.split .s span{font-size:.8rem;color:var(--quiet)}
.split .s.hl{background:var(--ec-bg)}.split .s.hl b{color:var(--ec)}
.phases{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin-top:6px}
@media (max-width:860px){.phases{grid-template-columns:1fr}}
.phase{border:1px solid var(--line);border-radius:14px;background:var(--panel);overflow:hidden}
.phase .ph-h{padding:10px 14px;background:var(--soft);font-size:.7rem;font-weight:700;text-transform:uppercase;letter-spacing:.08em;color:var(--quiet);display:flex;justify-content:space-between}
.phase ol{list-style:none;margin:0;padding:6px 0}
.phase li{display:grid;grid-template-columns:30px 1fr;gap:8px;padding:9px 14px;align-items:start}
.phase li+li{border-top:1px solid var(--line)}
.phase li .no{font-family:"JetBrains Mono",monospace;font-size:.72rem;font-weight:700;color:var(--ec);padding-top:2px}
.phase li b{display:block;font-size:.9rem}
.phase li span{display:block;font-size:.78rem;color:var(--quiet);font-style:italic}
.motto{margin:0 0 14px;padding:12px 16px;border-left:3px solid var(--ec);background:var(--ec-bg);border-radius:0 12px 12px 0;font-size:.95rem;font-weight:600}
.types{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px}
@media (max-width:860px){.types{grid-template-columns:repeat(2,minmax(0,1fr))}}
.ty{border:1px solid var(--line);border-radius:12px;padding:12px 14px;background:var(--panel);position:relative}
.ty .l{font-family:"JetBrains Mono",monospace;font-size:.7rem;font-weight:700;color:var(--quiet)}
.ty b{display:block;font-size:.92rem;margin:2px 0 4px}
.ty p{margin:0;font-size:.78rem;color:var(--quiet)}
.ty .t{position:absolute;top:10px;right:12px;font-family:"JetBrains Mono",monospace;font-size:.68rem;font-weight:700;padding:2px 7px;border-radius:999px;background:var(--soft)}
.ty.hot{border-color:var(--ec)}.ty.hot .t{background:var(--ec);color:#fff}
.ty.warm .t{background:var(--ec-bg);color:var(--ec)}
.rule{margin-top:14px;font-size:.86rem;text-align:center;color:var(--quiet)}.rule b{color:var(--ink)}
.fun{display:flex;flex-direction:column;align-items:center;gap:5px}
.fun .st{height:38px;border-radius:8px;display:flex;align-items:center;justify-content:space-between;padding:0 14px;color:#fff;font-size:.82rem;font-weight:600;background:var(--ink);transform-origin:center;animation:growx .6s cubic-bezier(.2,.7,.2,1) both}
.fun .st small{font-weight:500;opacity:.75;font-size:.7rem}
.lead2{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.lead2 .cell b.h{display:block;font-size:.7rem;font-weight:700;text-transform:uppercase;letter-spacing:.08em;margin-bottom:6px}
.lead2 ul{margin:0;padding-left:16px;font-size:.84rem}
.pipe{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:8px;margin:4px 0 6px}
@media (max-width:860px){.pipe{grid-template-columns:1fr}}
.pipe .stg{border:1px solid var(--line);border-radius:10px;padding:10px 12px;background:var(--panel);font-size:.82rem}
.pipe .stg b{display:block;font-size:.86rem;margin-bottom:6px}
.dots{display:flex;flex-wrap:wrap;gap:4px}
.dots i{width:12px;height:12px;border-radius:3px;background:color-mix(in srgb,var(--flow) 70%,var(--panel))}
.dots i.x{background:var(--ec);box-shadow:0 0 0 3px var(--ec-bg)}
.legend{display:flex;gap:16px;font-size:.74rem;color:var(--quiet);margin:4px 0 14px}
.legend i{display:inline-block;width:10px;height:10px;border-radius:3px;margin-right:5px;vertical-align:-1px}
.days{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
@media (max-width:860px){.days{grid-template-columns:1fr}}
.day{border-radius:12px;padding:12px 14px;background:var(--soft)}
.day b{display:block;font-family:"JetBrains Mono",monospace;font-size:.78rem;color:var(--ec);margin-bottom:2px}
.day strong{display:block;font-size:.9rem;margin-bottom:4px}
.day p{margin:0;font-size:.8rem;color:var(--quiet)}
.hub5{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:12px}
@media (max-width:980px){.hub5{grid-template-columns:repeat(2,minmax(0,1fr))}}
.qs{margin:0;padding-left:18px}.qs li{margin-bottom:6px}
</style>
"""
head = head.replace('</style>\n</head>', EXTRA_CSS + '</head>', 1)
assert EXTRA_CSS in head

def write(name, title, steps):
    h = head.replace('<title>Mein Beitrag bei Europcar</title>', '<title>' + title + '</title>')
    (here / name).write_text(h + 'window.VIEW={steps:[' + steps + tail, encoding='utf-8')

# ------------------------------------------------------------------ MARKT
MARKT = r"""
 {t:'Comeback in Zahlen',h:'Tesla hat seine Neuzulassungen in Deutschland 2026 verdreifacht.',
  render:function(el){
   var K=[['47.742','Tesla-Neuzulassungen Jan–Okt 2026','+206,1 %',''],['698.230','E-Autos (BEV) gesamt Jan–Okt','+60,7 %','ink'],['37 %','E-Auto-Anteil an allen Pkw im Oktober','94.086 BEV','ink'],['Platz 5','bei den E-Auto-Marken','hinter VW, Skoda, BMW, Mercedes','ink']];
   el.innerHTML='<div class="kick">Deutschland · Januar bis Oktober 2026</div><p class="lead">Der Markt für reine E-Autos wächst stark. Tesla wächst noch schneller, ist aber nicht Marktführer.</p>'+
   '<div class="kpis">'+K.map(function(k,i){return'<div class="kpi pop '+k[3]+'" style="animation-delay:'+(i*.12)+'s"><b>'+k[0]+'</b><span>'+k[1]+'</span><i>'+k[2]+'</i></div>'}).join('')+'</div>'+
   '<div class="split fade" style="animation-delay:.6s"><div class="s hl"><b>8.038</b><span>Model Y im September: meistzugelassenes Auto Deutschlands, vor dem VW Golf</span></div><div class="s"><b>Ø 6,8 %</b><span>Tesla-Anteil am E-Auto-Markt Jan–Okt (47.742 von 698.230)</span></div></div>'+
   '<div class="src">Quelle: Kraftfahrt-Bundesamt, Neuzulassungen, nach Berichten von mobiflip, notebookcheck, electrive und AUTO BILD. Stand 24.11.2026.</div>'},
  detail:{tag:'Markt',name:'Comeback in Zahlen',
   html:'<div style="max-width:85ch"><p style="margin:0 0 8px">Tesla kommt von Januar bis Oktober auf 47.742 Neuzulassungen in Deutschland, ein Plus von 206,1 Prozent.</p><p style="margin:0 0 8px">Der gesamte Markt für reine E-Autos wächst um 60,7 Prozent; im Oktober war mehr als jedes dritte neue Auto elektrisch.</p><p style="margin:0">Wichtig für die Einordnung: Bei den E-Auto-Marken liegt Tesla auf Platz fünf. Beim Einzelmodell war das Model Y im September die Nummer eins aller Pkw.</p></div>'}},
 {t:'Quartalswellen',h:'Das Volumen kommt am Quartalsende.',
  render:function(el){
   var M=[['Jan',1301,''],['Feb',2276,'d'],['Mär',9252,'q'],['Apr',3149,''],['Mai',5111,''],['Jun',7768,'q'],['Jul',367,''],['Aug',3034,''],['Sep',12552,'q'],['Okt',2932,'']],mx=12552,f=function(n){return n.toLocaleString('de-DE')};
   el.innerHTML='<div class="kick">Tesla-Neuzulassungen in Deutschland 2026 · pro Monat</div><p class="lead">März, Juni und September sind ein Vielfaches der übrigen Monate. Genau dann ist der Store am stärksten gefordert.</p>'+
   '<div class="wave">'+M.map(function(m,i){return'<div class="c '+m[2]+'"><span class="v">'+f(m[1])+'</span><div class="bar" style="height:'+Math.max(1.5,m[1]/mx*100).toFixed(1)+'%;animation-delay:'+(i*.06)+'s"></div></div>'}).join('')+'</div>'+
   '<div class="mlab">'+M.map(function(m){return'<span class="'+(m[2]==='q'?'q':'')+'">'+m[0]+'</span>'}).join('')+'</div>'+
   '<div class="split fade" style="margin-top:16px;animation-delay:.7s"><div class="s hl"><b>× 4–21</b><span>Quartalsende gegenüber Folgemonat: Juni/Juli ≈ 21×, September/Oktober ≈ 4×</span></div><div class="s"><b>47.742</b><span>Summe der zehn Monate = Jahreswert. Februar abgeleitet aus Q1 (12.829).</span></div></div>'+
   '<div class="src">Quelle: KBA-Monatswerte nach Berichten von notebookcheck, t3n, MarketScreener, electrive, heidelberg24, ElektroQuatsch, AUTO BILD. Neuzulassungen sind nicht gleich Verkäufe.</div>'},
  detail:{tag:'Markt',name:'Quartalswellen',
   html:'<div style="max-width:85ch"><p style="margin:0 0 8px">Die Zahlen zeigen ein klares Muster: Spitzen im letzten Monat jedes Quartals, danach ein deutlicher Rückgang. Im Juli waren es nur 367 Neuzulassungen, im September 12.552.</p><p style="margin:0 0 8px">Für den Store heißt das: In diesen Wochen kommen viele Übergaben zusammen. Vorbereitung entscheidet, ob Auslieferungen pünktlich laufen.</p><p style="margin:0">Vorsicht bei der Deutung: Nationale Zulassungsspitzen sagen nichts darüber, wann der Store die meisten Besucher hat. Das würde ich im Gespräch lernen wollen.</p></div>'}},
 {t:'Wettbewerb',h:'Platz 5 bei den E-Marken, aber klar vor BYD bei reinen E-Autos.',
  render:function(el){
   var B=[['VW',87907,''],['Skoda',63760,''],['BMW',56717,''],['Mercedes',53099,''],['Tesla',47742,'t'],['Seat',33695,''],null,['BYD',18716,'b']],f=function(n){return n.toLocaleString('de-DE')};
   el.innerHTML='<div class="cols2"><div><div class="kick">Neuzulassungen reiner E-Autos · Jan–Okt 2026</div><div class="hb" style="margin-top:12px">'+
   B.map(function(b,i){if(!b)return'<div class="sep">Zum Vergleich</div>';return'<span class="'+(b[2]?'me':'')+'">'+b[0]+'</span><div class="tr"><div class="f '+b[2]+'" style="width:'+(b[1]/87907*100).toFixed(1)+'%;animation-delay:'+(i*.07)+'s"></div></div><span class="val '+(b[2]?'me':'')+'">'+f(b[1])+'</span>'}).join('')+
   '</div></div><div><div class="kick">BYD: gleichauf nur mit Hybriden</div><div class="split" style="grid-template-columns:1fr;margin-top:12px"><div class="s"><b>47.961</b><span>BYD gesamt Jan–Okt (+216,1 %) · Tesla: 47.742</span></div><div class="s hl"><b>18.716</b><span>davon reine E-Autos. Tesla verkauft rund 2,5-mal so viele BEV.</span></div><div class="s"><b>200+ → 350</b><span>BYD-Händlerstandorte Ende Mai, Ziel bis Jahresende</span></div></div></div></div>'+
   '<div class="src">Quellen: KBA nach mobiflip und heidelberg24; Händlernetz nach elektronik-zeit und ElektroQuatsch.</div>'},
  detail:{tag:'Markt',name:'Wettbewerb',
   html:'<div style="max-width:85ch"><p style="margin:0 0 8px">Bei den E-Auto-Marken liegen VW, Skoda, BMW und Mercedes vor Tesla. BYD liegt in der Gesamtzahl gleichauf, aber über 60 Prozent davon sind überwiegend Plug-in-Hybride.</p><p style="margin:0 0 8px">Der eigentliche Hebel von BYD ist die Nähe: ein schnell wachsendes Händlernetz, Ziel 15 bis 20 Minuten zum nächsten Partner.</p><p style="margin:0"><b>Meine Folgerung:</b> Tesla hat weniger Standorte. Also muss jeder Store mehr aus jeder Probefahrt und jedem Kontakt machen. Genau da sehe ich die Supervisor-Rolle.</p></div>'}},
 {t:'Berlin & Prämie',h:'Berlin kauft überdurchschnittlich elektrisch; die Prämie bringt preissensible Privatkunden.',
  render:function(el){
   el.innerHTML='<div class="cols2"><div><div class="kick">Berlin · 1. Halbjahr 2026</div><div class="hb" style="margin-top:12px">'+
   [['Spitze',27,'~ 27 %',''],['Berlin',25.9,'25,9 %','t'],['Deutschland',24.8,'24,8 %','']].map(function(r,i){return'<span class="'+(r[3]?'me':'')+'">'+r[0]+'</span><div class="tr"><div class="f '+r[3]+'" style="width:'+(r[1]/30*100)+'%;animation-delay:'+(i*.1)+'s"></div></div><span class="val '+(r[3]?'me':'')+'">'+r[2]+'</span>'}).join('')+
   '<div class="sep">Bestand Berlin, Ende Q1</div><span>E-Autos</span><div class="tr"><div class="f" style="width:14%"></div></div><span class="val">gut 4 %</span></div>'+
   '<p class="src">Anteil an Neuzulassungen und Anteil am Bestand sind zwei verschiedene Größen.</p></div>'+
   '<div><div class="kick">Preis & E-Auto-Prämie 2026</div><div class="split" style="grid-template-columns:1fr 1fr;margin-top:12px"><div class="s hl"><b>40.970 €</b><span>Model Y Standard, aktueller Preis</span></div><div class="s"><b>1.500–6.000 €</b><span>Prämie je nach Einkommen, Kindern, Antrieb</span></div><div class="s"><b>≤ 80.000 €</b><span>zu versteuerndes Haushaltseinkommen (bis 90.000 € mit 2+ Kindern)</span></div><div class="s"><b>nach Zulassung</b><span>Antrag, rückwirkend ab 01.01.2026; nur Privatpersonen</span></div></div></div></div>'+
   '<div class="src">Quellen: Berliner Zeitung, dpa, notebookcheck; Bundesregierung, BMU, Verbraucherzentrale NRW.</div>'},
  detail:{tag:'Markt',name:'Berlin & Prämie',
   html:'<div style="max-width:85ch"><p style="margin:0 0 8px">In Berlin war im ersten Halbjahr mehr als jeder vierte Neuwagen elektrisch, mehr als im Bundesdurchschnitt. Im gesamten Bestand sind es erst gut vier Prozent.</p><p style="margin:0">Die neue Prämie ist einkommensabhängig und wird erst nach der Zulassung beantragt. Wer das im Store sicher erklärt, nimmt Unsicherheit aus dem Kauf. Plug-in-Hybride werden ebenfalls gefördert, was BYD nützt.</p></div>'}}
"""

# ------------------------------------------------------------------ STORE
STORE = r"""
 {t:'Verkaufsprozess',h:'Jeder Besucher begeistert, jeder Interessent qualifiziert, jeder Käufer begleitet.',
  render:function(el){
   var P=[['Erlebnis','1–3',[['Begrüßen','„Schauen Sie sich gern in Ruhe um.“'],['Einstieg','kurze Demo, Signale lesen'],['Einordnen','„Was fahren Sie heute?“']]],
          ['Beratung','4–6',[['Bedarfsanalyse','Laden, Zeitpunkt, privat oder Firma'],['Probefahrt','das stärkste Werkzeug'],['Angebot','echter Preis inklusive Prämie']]],
          ['Abschluss','7–9',[['Abschluss','oder nächster Schritt mit Datum'],['Übergabe','vorbereitet, ohne Überraschungen'],['Nachbetreuung','Anruf nach 7 Tagen, Empfehlungen']]]],n=0;
   el.innerHTML=NOTE+'<div class="motto fade">Jeder Besucher geht begeistert raus, jeder Interessent wird qualifiziert, jeder Käufer wird bis zur Übergabe begleitet.</div>'+
   '<div class="phases">'+P.map(function(p,i){return'<div class="phase fade" style="animation-delay:'+(.15+i*.15)+'s"><div class="ph-h"><span>'+p[0]+'</span><span>'+p[1]+'</span></div><ol>'+p[2].map(function(s){n++;return'<li><span class="no">0'+n+'</span><div><b>'+s[0]+'</b><span>'+s[1]+'</span></div></li>'}).join('')+'</ol></div>'}).join('')+'</div>'},
  detail:{tag:'Store',name:'Fünf Fragen zum Einordnen',
   html:'<div class="cols"><div class="cell"><b class="h">Im Gespräch, nicht als Verhör</b><ul style="margin:6px 0 0;padding-left:16px"><li>„Was fahren Sie heute?“</li><li>„Wann soll das neue Auto da sein?“</li><li>„Wo würden Sie laden?“</li><li>„Privat oder als Firmenwagen?“</li><li>„Haben Sie sich schon andere Modelle angeschaut?“</li></ul></div><div class="cell"><b class="h">Kaufsignale</b>Kommt mit Partner oder Familie, setzt sich nach hinten, misst den Kofferraum, fragt nach Lieferzeit, Finanzierung oder Inzahlungnahme.</div></div>'}},
 {t:'Kunden einordnen',h:'Zeit dort investieren, wo sie den größten Unterschied macht.',
  render:function(el){
   var T=[['A','Neugierige','2–5 min','Kurzes Erlebnis, QR-Code für die Probefahrt',''],['B','Informationssammler','10–15 min','Laden und Gesamtkosten erklären, Kontakt sichern',''],['C','Vergleicher','15–20 min','Ehrliche Unterschiede zu BYD oder VW, Probefahrt','warm'],['D','Zweifler','15–20 min','Reichweite und Laden mit echten Daten und Probefahrt','warm'],
          ['E','Kaufbereit','Priorität','Konfiguration, Finanzierung, Liefertermin','hot'],['F','Tesla-Fahrer','5–10 min','Bindung, Wechsel, Empfehlungen',''],['G','Firmenkunden','weiterleiten','An den passenden Kanal übergeben','']];
   el.innerHTML='<div class="types">'+T.map(function(t,i){return'<div class="ty pop '+t[4]+'" style="animation-delay:'+(i*.08)+'s"><span class="l">'+t[0]+'</span><span class="t">'+t[2]+'</span><b>'+t[1]+'</b><p>'+t[3]+'</p></div>'}).join('')+
   '<div class="ty fade" style="animation-delay:.6s;background:var(--soft);border-style:dashed"><span class="l">Regel</span><b>Heiß · warm · kalt</b><p>Heiß hat Vorrang, warm bekommt eine Probefahrt, kalt ein Erlebnis und den Kontakt.</p></div></div>'+
   '<div class="rule fade" style="animation-delay:.8s"><b>Niemand geht ohne nächsten Schritt</b>, auch nicht die Neugierigen von heute: Sie sind die Kunden von morgen.</div>'},
  detail:{tag:'Store',name:'Freundlich zu Neugierigen, fokussiert bei Interessenten',
   html:'<div class="cols"><div class="cell"><b class="h">Neugierige</b>Keine Qualifizierungsfragen in der ersten Minute, eine Demo von zwei Minuten für alle. „Wenn Sie es irgendwann ausprobieren möchten, hier können Sie direkt eine Probefahrt buchen.“</div><div class="cell"><b class="h">Spitzenzeiten</b>Eine Person als Gastgeber für Neugierige, die Berater für Interessenten. Das Team erfasst den Kundentyp im CRM, damit sichtbar wird, was konvertiert.</div></div>'}},
 {t:'Funnel & Frühindikatoren',h:'Bestellungen sind das Ergebnis vieler Schritte davor.',
  render:function(el){
   var S=[['Besucher',100],['Verkaufschancen',84],['Probefahrten',68],['Nachfassen',54],['Bestellungen',41],['Auslieferung & CSAT',30]];
   el.innerHTML='<div class="cols2"><div><div class="kick">Funnel im Store · schematisch, keine Store-Daten</div><div class="fun" style="margin-top:12px">'+S.map(function(s,i){return'<div class="st" style="width:'+s[1]+'%;animation-delay:'+(i*.1)+'s;'+(i===3?'background:var(--ec)':'')+'"><span>'+s[0]+'</span><small>0'+(i+1)+'</small></div>'}).join('')+'</div><div class="src" style="text-align:center">Rot markiert: die Stelle, die ich zuerst prüfen würde (Hypothese)</div></div>'+
   '<div><div class="kick">Wo steuere ich?</div><div class="lead2" style="margin-top:12px"><div class="cell"><b class="h" style="color:var(--flow)">Frühindikatoren</b><ul><li>Verkaufschancen</li><li>Gebuchte Probefahrten</li><li>Nachfassaktionen</li><li>Aktuelle Pipeline</li><li>Coaching</li></ul></div><div class="cell"><b class="h">Ergebnisse</b><ul><li>Bestellungen</li><li>Auslieferungen</li><li>Zielerreichung</li><li>Kundenzufriedenheit</li></ul></div></div>'+
   '<div class="principle fade" style="margin-top:12px;animation-delay:.5s">Wer nur am Monatsende auf die Bestellungen schaut, reagiert zu spät.</div></div></div>'},
  detail:{tag:'Store',name:'Wenn der Store seine Ziele nicht erreicht',
   html:'<div style="max-width:85ch"><p style="margin:0 0 8px">„Zuerst würde ich den Sales Funnel analysieren: Liegt es an den Leads, den Probefahrten, der Conversion oder am Follow-up? Dann direkt auf der Verkaufsfläche beobachten und mit dem Team konkrete Maßnahmen festlegen, mit klaren Verantwortlichkeiten, täglich überprüft.“</p><p style="margin:0"><b>Beleg:</b> Bei Bolt habe ich den Funnel von der Registrierung bis zur ersten Fahrt gemessen, mit Fahrern und Flottenbetreibern gesprochen und mit sechs Maßnahmen die Aktivierung von 25 auf 58 Prozent gebracht.</p></div>'}},
 {t:'Auslieferung & Quartalsende',h:'Steuerung über Ausnahmen: jeden Tag sehen, welche Bestellung hängt.',
  render:function(el){
   var P=[['Finanzierung',[0,0,0,0,1,0,0,0]],['Zahlung',[0,0,0,0,0,0,0,0]],['Unterlagen & Zulassung',[0,1,0,0,0,0,1,0]],['Fahrzeug bereit',[0,0,0,0,0,0,0,0]],['Termin & App',[0,0,0,1,0,0,0,0]]];
   el.innerHTML=NOTE+'<div class="kick">Vor der Übergabe · schematisch</div><div class="pipe">'+P.map(function(p,i){return'<div class="stg fade" style="animation-delay:'+(i*.1)+'s"><b>'+p[0]+'</b><div class="dots">'+p[1].map(function(x){return'<i class="'+(x?'x':'')+'"></i>'}).join('')+'</div></div>'}).join('')+'</div>'+
   '<div class="legend"><span><i style="background:color-mix(in srgb,var(--flow) 70%,#fff)"></i>läuft</span><span><i style="background:var(--ec)"></i>hängt: heute klären</span></div>'+
   '<div class="flowm"><div class="h">Meine Erfahrung · Nexio Fleet</div><div></div><div class="h">Übertragen auf den Store</div>'+
   [['Fünfstufige Pipeline, drei Stufen automatisch','Phasen von der Bestellung bis zur Übergabe'],['Betreiber prüfen nur markierte Ausnahmen','Das Team bearbeitet nur hängende Bestellungen'],['Ein Zyklus in einer Sitzung statt Monatsrekonstruktion','Täglicher Blick statt Überraschung am Übergabetag']].map(function(m,i){var d='style="animation-delay:'+(.4+i*.12)+'s"';return'<div class="a fade" '+d+'>'+m[0]+'</div><div class="ar fade" '+d+'>→</div><div class="b fade" '+d+'>'+m[1]+'</div>'}).join('')+'</div>'},
  detail:{tag:'Store',name:'Quartalsende planbar machen',
   html:'<div style="max-width:85ch"><p style="margin:0 0 8px">„Bei Nexio Fleet habe ich eine fünfstufige Compliance-Pipeline aufgebaut: Die ersten drei Stufen laufen automatisch, die Betreiber prüfen nur noch markierte Ausnahmen. Das Prinzip würde ich auf die Auslieferung übertragen: jeden Tag sehen, welche Bestellungen hängen, statt es am Übergabetag zu merken.“</p><p style="margin:0">Frage an das Team: <b>„Wo hakt es typischerweise vor einer Auslieferung, und wie läuft die Zusammenarbeit mit dem Delivery-Team?“</b></p></div>'}}
"""

# ------------------------------------------------------------------ TESLA
TESLA = r"""
 {t:'Mein Verständnis der Rolle',h:'Der Store Supervisor übersetzt Ziele in den Alltag auf der Fläche.',
  render:function(el){
   var T=[['Ziele umsetzen',['Vision und Strategie der Geschäftsleitung im Store umsetzen','Prioritäten klar machen']],['Operative Exzellenz',['Überblick über das Tagesgeschäft','Basics zuverlässig, kontinuierlich verbessern']],['Team entwickeln',['Coachen, schulen, entwickeln','Praktischer Ansatz auf der Fläche']],['Eskalationen lösen',['Schnell und im Interesse des Kunden','Team bei schwierigen Fällen stützen']],['Tagesgeschäft',['Chancen, Probefahrten, Pipeline, Nachfassen','Bestellungen bis zur Auslieferung, hohe CSAT']]];
   el.innerHTML=NOTE+'<div class="hub"><div class="core pop"><svg width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="#fff" stroke-width="1.7"><circle cx="10" cy="10" r="3"/><circle cx="10" cy="10" r="8"/></svg>Store Supervisor <small>· Mall of Berlin · berichtet an Store/Area Manager</small></div></div>'+
   '<div class="hub5">'+T.map(function(t,i){return'<div class="task fade" style="animation-delay:'+(.2+i*.12)+'s"><span class="n">0'+(i+1)+'</span><b>'+t[0]+'</b><ul>'+t[1].map(function(x){return'<li>'+x+'</li>'}).join('')+'</ul></div>'}).join('')+'</div>'},
  detail:{tag:'Grundlage',name:'Stellenausschreibung · Verkaufsleiter / Store Supervisor (m/w/d)',
   html:'<div style="max-width:85ch"><p style="margin:0 0 8px">Nach meinem Verständnis ist der Store Supervisor Teil des Führungsteams und verantwortet, dass der Standort läuft und seine Ziele erreicht.</p><p style="margin:0 0 8px">Ich sehe fünf Aufgaben: Ziele der Geschäftsleitung umsetzen, operative Exzellenz sichern, das Team praktisch entwickeln, Eskalationen schnell lösen und das Tagesgeschäft von der Verkaufschance bis zur Auslieferung steuern.</p><p style="margin:0">Das ist mein Verständnis aus der Ausschreibung, nicht aus internen Abläufen. Deshalb würde ich zuerst zuhören und mitarbeiten.</p></div>'}},
 {t:'Wie ich vorgehe',h:'Erst verstehen und mitarbeiten, dann gemeinsam verbessern.',
  render:function(el){
   var M=[['Frontline & Spitzen','Wolt · vom Kurier ins HQ','Kundenerlebnis und Quartalsspitzen'],['Funnel messen','Bolt · Aktivierung 25 → 58 %','Von der Probefahrt zur Bestellung'],['Team & Partner','Bliq · vier direkte Reports','Store-Team coachen und entwickeln'],['Steuerung über Ausnahmen','Nexio Fleet · fünfstufige Pipeline','Auslieferungsvorbereitung']];
   el.innerHTML='<div class="principle fade">Ich würde nicht einfach Modelle aus anderen Firmen übertragen. Zuerst möchte ich verstehen, wie der Store heute arbeitet, gemeinsam mit dem Store Manager und dem Team.</div>'+
   '<div class="flowm"><div class="h">Meine Erfahrung</div><div></div><div class="h">Aufgabe bei Tesla</div>'+
   M.map(function(m,i){var d='style="animation-delay:'+(.2+i*.12)+'s"';return'<div class="a fade" '+d+'><b>'+m[0]+'</b><small>'+m[1]+'</small></div><div class="ar fade" '+d+'>→</div><div class="b fade" '+d+'><b>'+m[2]+'</b></div>'}).join('')+'</div>'+
   '<div class="days" style="margin-top:16px">'+[['Tag 1–30','Verstehen','Team, Abläufe und Kennzahlen kennenlernen, mit dem Store Manager Erwartungen abstimmen.'],['Tag 31–60','Stärken','Basics festigen, gezielt coachen, Nachfassen der Pipeline verbessern.'],['Tag 61–90','Verankern','Was funktioniert, standardisieren und dem Team mehr Eigenverantwortung geben.']].map(function(d,i){return'<div class="day fade" style="animation-delay:'+(.7+i*.12)+'s"><b>'+d[0]+'</b><strong>'+d[1]+'</strong><p>'+d[2]+'</p></div>'}).join('')+'</div>'},
  detail:{tag:'Vorgehen',name:'Erste 90 Tage',
   html:'<div style="max-width:85ch"><p style="margin:0 0 8px">„In den ersten dreißig Tagen würde ich vor allem zuhören und beobachten: das Team, die Abläufe, die Kennzahlen. Danach würde ich mit dem Store Manager zwei, drei Hebel priorisieren und gezielt angehen.“</p><p style="margin:0">Keine Zahlenversprechen ohne Kenntnis des Stores. Frage zurück: <b>„Woran würden Sie in den ersten drei Monaten erkennen, dass ich als Store Supervisor gute Arbeit mache?“</b></p></div>'}},
 {t:'Zusammengefasst',h:'Frontline, Funnel und Teamführung.',
  render:function(el){
   var I={car:'<svg viewBox="0 0 40 40" fill="none" stroke="#c8102e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 25v-5l4-7h18l4 7v5z"/><circle cx="13" cy="27" r="3" fill="#fff"/><circle cx="27" cy="27" r="3" fill="#fff"/></svg>',
     fun:'<svg viewBox="0 0 40 40" fill="none" stroke="#c8102e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9h28l-10 12v9l-8 3V21z"/></svg>',
     team:'<svg viewBox="0 0 40 40" fill="none" stroke="#c8102e" stroke-width="2" stroke-linecap="round"><circle cx="20" cy="13" r="5"/><circle cx="9" cy="17" r="3.5"/><circle cx="31" cy="17" r="3.5"/><path d="M11 33c0-5 4-9 9-9s9 4 9 9M3 31c0-3.5 2.5-6 6-6M37 31c0-3.5-2.5-6-6-6"/></svg>'};
   var P=[['car','Frontline & Kunden','Wolt · Bolt · Bliq · Nexio'],['fun','Funnel & Daten','Von der Probefahrt zur Bestellung'],['team','Teamführung','Klare Ziele · Coaching · Feedback']];
   el.innerHTML='<div class="kick" style="text-align:center;margin-top:6px">Meine Kombination</div><div class="pillars">'+P.map(function(p,i){return'<div class="pil pop" style="animation-delay:'+(i*.15)+'s">'+I[p[0]]+'<b>'+p[1]+'</b><span>'+p[2]+'</span></div>'}).join('')+'</div>'+
   '<div class="thanks fade" style="animation-delay:1s">Vielen Dank. Ich freue mich auf eure Fragen.</div>'},
  detail:{tag:'Fragen',name:'Meine Fragen an das Team',
   html:'<ol class="qs" style="max-width:85ch"><li>Welche KPIs schaut ihr euch wöchentlich für einen Supervisor an, und wie sieht ein guter Monat aus?</li><li>Welche Entscheidungen kann der Store Supervisor eigenständig treffen?</li><li>Wie erlebt ihr das Quartalsende, wenn viele Auslieferungen zusammenkommen?</li><li>Wo verliert ihr die meisten Interessenten?</li><li>Gibt es Supervisor, die inzwischen einen eigenen Store führen? Was hat den Unterschied gemacht?</li><li>Wie geht es nach heute weiter, und bis wann entscheidet ihr?</li></ol>'}}
"""
write('markt_src.html', 'Tesla · Markt 2026', MARKT)
write('store_src.html', 'Store-Betrieb & Verkauf', STORE)
write('tesla_src.html', 'Mein Beitrag bei Tesla', TESLA)
print('views ok')
