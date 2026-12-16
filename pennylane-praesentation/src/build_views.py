import re
tpl=open('p5.html',encoding='utf-8').read()
head,_=tpl.split('window.VIEW={steps:[',1)
tail=tpl[tpl.index(']};',tpl.index('window.VIEW')):]
head=head.replace('<html lang="de"','<html lang="en"')
head=head.replace('Mein Verständnis aus der Stellenausschreibung – keine Kenntnis interner Tesla-Prozesse','Based on the job description, the Candidate Book and my intro call – no knowledge of internal Pennylane processes')
def write(name,title,steps):
    h=re.sub(r'<title>.*?</title>','<title>'+title+'</title>',head,count=1)
    open(name,'w',encoding='utf-8').write(h+'window.VIEW={steps:['+steps+tail)

# ---------------- P2 Pennylane in Germany
P2=r"""
 {t:'Where Germany stands',h:'More than a year after launch, the German business is building momentum.',
  render:function(el){
   var K=[['~600','SMEs using Pennylane in Germany','Oct 2026',''],['40+','accounting firms at the partner event','incl. 5 of the top 15','ink'],['16','customer workshops','incl. in-person book-closing demos','ink'],['PKF','first key account','pilot running','ink']];
   el.innerHTML='<div class="kick">Pennylane Germany · October 2026 snapshot</div><p class="lead">The 0→1 phase is done. The model that worked in France (SMEs and partner firms together) is being rebuilt for Germany.</p>'+
   '<div class="kpis">'+K.map(function(k,i){return'<div class="kpi pop '+k[3]+'" style="animation-delay:'+(i*.12)+'s"><b>'+k[0]+'</b><span>'+k[1]+'</span><i>'+k[2]+'</i></div>'}).join('')+'</div>'+
   '<div class="split fade" style="animation-delay:.6s"><div class="s hl"><b>1.3M SMEs · 7,000+ firms</b><span>Group level: France, Germany and Spain, offices in Paris and Berlin</span></div><div class="s"><b>ZUGFeRD · tax advisers</b><span>German product: shared workspace for businesses and their tax advisers</span></div></div>'+
   '<div class="src">Source: Pennylane Candidate Book, section International, October 2026 snapshot.</div>'},
  detail:{tag:'Market',name:'Where Germany stands',
   html:'<div style="max-width:85ch"><p style="margin:0 0 8px">Germany has around 600 SMEs on Pennylane, a first key account (PKF) in pilot and a growing network of partner accounting firms.</p><p style="margin:0"><b>My reading:</b> the hard part now is not proving the product, it is making the commercial engine repeatable while the team grows.</p></div>'}},
 {t:'Year-end ambitions',h:'Ambitious targets on SMEs, firm adoption and team size.',
  render:function(el){
   var vat='';for(var i=0;i<10;i++)vat+='<i class="'+(i<1?'x':'')+'" style="width:22px;height:22px;border-radius:6px"></i>';
   el.innerHTML='<div class="kick">Ambitions for end of 2026 · not achieved results</div><p class="lead">Three goals that all depend on how well Sales, Success and partner firms work together.</p>'+
   '<div class="hb" style="grid-template-columns:9em minmax(0,1fr) 7em;margin:10px 0 18px">'+
   '<span>SMEs today</span><div class="tr"><div class="f" style="width:60%"></div></div><span class="val">~600</span>'+
   '<span class="me">SME goal</span><div class="tr"><div class="f t" style="width:100%"></div></div><span class="val me">1,000</span>'+
   '<span>Team today</span><div class="tr"><div class="f" style="width:60%"></div></div><span class="val">~45</span>'+
   '<span class="me">Team plan</span><div class="tr"><div class="f t" style="width:100%"></div></div><span class="val me">75+</span></div>'+
   '<div class="cols2 fade" style="animation-delay:.5s"><div><div class="kick">Firm adoption: 10 firms, each filing VAT for 5+ SMEs</div><div class="dots" style="gap:6px;margin-top:8px">'+vat+'</div><p class="src">1 of 10 firms reached the milestone (October 2026).</p></div>'+
   '<div class="split" style="grid-template-columns:1fr"><div class="s hl"><b>from Q1 2027</b><span>New joiners arriving; planning figures, alignment with the 2027 business plan still open</span></div></div></div>'+
   '<div class="src">Source: Pennylane Candidate Book, October 2026 update. Rounded planning figures.</div>'},
  detail:{tag:'Market',name:'Year-end ambitions',
   html:'<div style="max-width:85ch"><p style="margin:0 0 8px">Going from about 600 to 1,000 SMEs, getting firms to use book closing and VAT workflows, and growing the team from about 45 to 75+ people at the same time.</p><p style="margin:0">That is where a Strategy &amp; Operations role creates value: tools, processes and visibility that let the commercial team grow without losing speed.</p></div>'}},
 {t:'How the team works',h:'A small start-up inside a large scale-up, organised as a matrix with France.',
  render:function(el){
   var T=[['Sales','SMEs and accounting firms','France-based function'],['Success','onboarding and adoption','France-based function'],['Marketing','awareness and partner events','France-based function'],['GM Germany','Tobias Janiesch','local leadership']];
   el.innerHTML='<div class="kick">German team · Berlin office</div><p class="lead">German Sales, Success and Marketing work within their France-based functions, alongside the German General Manager.</p>'+
   '<div class="types">'+T.map(function(t,i){return'<div class="ty fade'+(i===3?' hot':'')+'" style="animation-delay:'+(i*.1)+'s"><span class="l">0'+(i+1)+'</span><b>'+t[0]+'</b><p>'+t[1]+'</p><span class="t">'+t[2]+'</span></div>'}).join('')+'</div>'+
   '<div class="motto fade" style="margin-top:16px;animation-delay:.5s">The new Strategy &amp; Operations function is the first of its kind for Germany, working alongside the Chief of Staff with a strong sales focus at first.</div>'+
   '<div class="src">Sources: Pennylane Candidate Book (International); intro call with the recruiter, 2 Dec 2026.</div>'},
  detail:{tag:'Market',name:'How the team works',
   html:'<div style="max-width:85ch"><p style="margin:0 0 8px">A matrix brings shared expertise from France and local customer focus. It also creates handovers and different priorities between functions.</p><p style="margin:0">My question: <b>where does the matrix create the most friction for the German teams today?</b></p></div>'}}
"""
write('p2.html','Pennylane in Germany',P2)

# ---------------- P3 Role fit
P3=r"""
 {t:'The role in one picture',h:'Make the German business teams faster, so the market can scale.',
  render:function(el){
   var T=[['Scale the sales motion',['Work closely with Sales first','Support the 1→∞ phase']],['Free up team time',['Less manual admin','Less searching for data']],['Simplify & localise',['Adapt global frameworks','Document every change']],['Enable & adopt',['Training and hands-on support','Daily tool adoption']],['Visibility for leadership',['Performance dashboards','Data-driven insights']]];
   el.innerHTML=NOTE+'<div class="hub"><div class="core pop"><svg width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="#fff" stroke-width="1.7"><circle cx="10" cy="10" r="3"/><circle cx="10" cy="10" r="8"/></svg>Strategy &amp; Operations <small>· Germany · alongside the Chief of Staff</small></div></div>'+
   '<div class="hub5">'+T.map(function(t,i){return'<div class="task fade" style="animation-delay:'+(.2+i*.12)+'s"><span class="n">0'+(i+1)+'</span><b>'+t[0]+'</b><ul>'+t[1].map(function(x){return'<li>'+x+'</li>'}).join('')+'</ul></div>'}).join('')+'</div>'},
  detail:{tag:'Basis',name:'Job description + intro call',
   html:'<div style="max-width:85ch"><p style="margin:0 0 8px">The job description sets the goal: boost the productivity of the German business teams through better tools, simpler processes and operational structure.</p><p style="margin:0">The intro call adds the context: this is the first S&amp;O function for Germany, the focus is scaling and accelerating, with Sales first, and not cost reduction or product management.</p></div>'}},
 {t:'Evidence map',h:'What the role needs, and where I have done it before.',
  render:function(el){
   var M=[['Scale & accelerate growth','Bliq · retention <50 → >80 %','Growth that holds'],['Free up team time','Nexio · ≈60–70 % less admin','Time back for selling'],['Simplify & adopt','Wolt · 525 contacts/week restructured','Processes teams use'],['End-to-end projects','Bliq · €3M ARR pilot in 4 months','Cross-functional delivery'],['Data before decisions','Bolt · activation 25 → 58 %','Dashboards & insights'],['Launch & localise','Bliq · supported the Poland launch','Global → German frameworks']];
   el.innerHTML='<div class="flowm"><div class="h">The role needs</div><div></div><div class="h">My evidence</div>'+
   M.map(function(m,i){var d='style="animation-delay:'+(.1+i*.1)+'s"';return'<div class="a fade" '+d+'><b>'+m[0]+'</b><small>'+m[2]+'</small></div><div class="ar fade" '+d+'>→</div><div class="b fade" '+d+'><b>'+m[1]+'</b></div>'}).join('')+'</div>'},
  detail:{tag:'Evidence',name:'Verified figures only',
   html:'<div style="max-width:85ch"><p style="margin:0 0 8px">All figures come from my CV and portfolio. Nexio: operators report about 60–70 % less admin time per compliance cycle (8 operators, 800+ drivers). Bliq: retention after the partner model redesign; the €3M ARR pilot was cross-functional.</p><p style="margin:0">Poland: I supported the launch on the operations side, activating fleets and drivers.</p></div>'}},
 {t:'Incentives tied to sales',h:'One thread across three roles: incentive systems linked to commercial results.',
  render:function(el){
   el.innerHTML='<div class="kick">Bolt → Bliq → Nexio Fleet</div><p class="lead">The role starts close to Sales. I have designed incentives that steer commercial behaviour three times.</p>'+
   '<div class="days">'+[['Bolt','Bonus schemes for fleet partners','First B2B negotiations backed by data: account management with fleet owners.'],['Bliq','Driver-incentive budgets','Decided how budgets were allocated and changed, and measured their results; Earnings-per-Hour model with SLAs.'],['Nexio Fleet','Account manager bonus','Helped hire a sales-linked account manager and designed their bonus system.']].map(function(d,i){return'<div class="day fade" style="animation-delay:'+(.2+i*.15)+'s"><b>'+d[0]+'</b><strong>'+d[1]+'</strong><p>'+d[2]+'</p></div>'}).join('')+'</div>'+
   '<div class="principle fade" style="margin-top:16px;animation-delay:.8s">Lesson from Bliq: incentives drive exactly the behaviour you measure, so measure the right thing.</div>'},
  detail:{tag:'Evidence',name:'Incentives tied to sales',
   html:'<div style="max-width:85ch"><p style="margin:0">At Bliq, oversupply started to hurt driver earnings because we rewarded registered vehicles rather than useful supply. I tightened the SLA to reward acceptance, low cancellation and peak availability. Partner retention stayed above 80 %.</p></div>'}}
"""
write('p3.html','The role and my evidence',P3)

# ---------------- P5 My contribution
P5=r"""
 {t:'How I would start',h:'Listen and map first, then quick wins, then scale what works.',
  render:function(el){
   el.innerHTML='<div class="principle fade">I would not copy models from other companies. First I want to understand where the German teams lose time today, together with Alexandre and the team leads.</div>'+
   '<div class="days" style="margin-top:16px">'+[['Day 1–30','Listen & map','Shadow Sales, Success and Support. Map where time goes and agree the KPIs that matter with the Chief of Staff.'],['Day 31–60','Quick wins','Pick two or three fixes with the biggest effect, roll them out with clear adoption KPIs.'],['Day 61–90','Scale & document','Turn what works into routines: dashboards, documented processes, onboarding for new joiners.']].map(function(d,i){return'<div class="day fade" style="animation-delay:'+(.3+i*.12)+'s"><b>'+d[0]+'</b><strong>'+d[1]+'</strong><p>'+d[2]+'</p></div>'}).join('')+'</div>'},
  detail:{tag:'Approach',name:'First 90 days',
   html:'<div style="max-width:85ch"><p style="margin:0 0 8px">No promises on numbers before knowing the teams. The first month is about listening and mapping, the second about a few visible improvements, the third about making them stick.</p><p style="margin:0">Question back: <b>“What would make the first 90 days in this role a clear success for you?”</b></p></div>'}},
 {t:'Summarised',h:'Scaling, sales-linked operations and automation.',
  render:function(el){
   var I={up:'<svg viewBox="0 0 40 40" fill="none" stroke="#17674f" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 30l9-9 6 6 13-13"/><path d="M26 14h8v8"/></svg>',
     deal:'<svg viewBox="0 0 40 40" fill="none" stroke="#17674f" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="20" cy="20" r="13"/><path d="M20 12v16M15.5 16.5c0-2 2-3 4.5-3s4.5 1 4.5 3-2 3-4.5 3-4.5 1-4.5 3 2 3 4.5 3 4.5-1 4.5-3"/></svg>',
     auto:'<svg viewBox="0 0 40 40" fill="none" stroke="#17674f" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="20" cy="20" r="5"/><path d="M20 5v5M20 30v5M5 20h5M30 20h5M9.4 9.4l3.5 3.5M27.1 27.1l3.5 3.5M9.4 30.6l3.5-3.5M27.1 12.9l3.5-3.5"/></svg>'};
   var P=[['up','Making growth scale','Wolt · Bolt · Bliq · Nexio'],['deal','Close to Sales','Partners · incentives · commercial offer'],['auto','Time back for teams','Data · automation · adoption']];
   el.innerHTML='<div class="kick" style="text-align:center;margin-top:6px">What I bring</div><div class="pillars">'+P.map(function(p,i){return'<div class="pil pop" style="animation-delay:'+(i*.15)+'s">'+I[p[0]]+'<b>'+p[1]+'</b><span>'+p[2]+'</span></div>'}).join('')+'</div>'+
   '<div class="thanks fade" style="animation-delay:1s">Thank you. I look forward to your questions.</div>'},
  detail:{tag:'Questions',name:'My questions',
   html:'<ol class="qs" style="max-width:85ch"><li>What would make the first 90 days in this role a clear success for you?</li><li>How do you see the split between your role and this one?</li><li>Where does the matrix with the France-based functions create the most friction today?</li><li>Where do the German teams lose the most time: CRM hygiene, handovers between Sales and Success, or reporting?</li><li>What are the next steps, and when do you decide?</li></ol>'}}
"""
write('p5n.html','My contribution at Pennylane',P5)
print('ok')
