"""
Week 3: builds an interactive HR dashboard (hr_dashboard.html) from hr_data_clean.csv.
No extra libraries are needed in the browser: the charts are drawn with plain SVG + JavaScript,
so the file works offline. Requires: pandas  (pip install pandas)
Usage:   python build_dashboard.py     then open hr_dashboard.html in any browser.
"""
import json
import pandas as pd

df = pd.read_csv("hr_data_clean.csv", parse_dates=["join_date"])
depts = sorted(df["department"].unique())
data = {
    "depts": depts,
    "d": [depts.index(x) for x in df["department"]],
    "s": df["monthly_salary"].tolist(),
    "a": (df["attrition"] == "Yes").astype(int).tolist(),
    "p": df["performance_rating"].tolist(),
    "j": df["job_satisfaction"].tolist(),
    "y": df["join_date"].dt.year.tolist(),
    "o": (df["overtime"] == "Yes").astype(int).tolist(),
}

TEMPLATE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>HR Analytics Dashboard</title>
<style>
:root{--ink:#1f2937;--mute:#6b7280;--bg:#f3f5f9;--card:#fff;--line:#e5e7eb;--blue:#2f5496;--red:#c00000;--grey:#b8c2d6}
*{box-sizing:border-box}body{margin:0;font-family:Arial,Helvetica,sans-serif;background:var(--bg);color:var(--ink)}
header{background:var(--blue);color:#fff;padding:18px 28px;display:flex;flex-wrap:wrap;gap:12px;justify-content:space-between;align-items:center}
h1{margin:0;font-size:22px}header p{margin:4px 0 0;font-size:13px;opacity:.85}
label{font-size:13px;margin-right:8px}select{padding:7px 10px;border-radius:6px;border:0;font-size:14px}
main{max-width:1100px;margin:0 auto;padding:20px}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px;margin-bottom:18px}
.kpi{background:var(--card);border-radius:10px;padding:14px 16px;border-left:5px solid var(--blue)}
.kpi.r{border-color:var(--red)}.kpi b{display:block;font-size:26px;margin-top:4px}.kpi span{font-size:12px;color:var(--mute)}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(440px,1fr));gap:16px}
.card{background:var(--card);border-radius:10px;padding:14px 16px}
.card h2{font-size:15px;margin:0 0 6px}.card svg{width:100%;height:auto}
.why{font-size:12.5px;color:var(--mute);margin:6px 0 0;line-height:1.45}.why b{color:var(--ink)}
footer{text-align:center;font-size:12px;color:var(--mute);padding:14px}
text{font-family:Arial,Helvetica,sans-serif}
@media(max-width:520px){.grid{grid-template-columns:1fr}}
</style></head><body>
<header><div><h1>HR Analytics Dashboard</h1><p>1,000 employees | simulated data | Week 3, HR Data Analyst Internship</p></div>
<div><label for="dept">Filter by department</label><select id="dept"></select></div></header>
<main>
<section class="kpis" id="kpis"></section>
<section class="grid">
<div class="card"><h2>Median monthly salary by department</h2><div id="c1"></div><p class="why"><b>What it shows:</b> IT pays the most and Sales and HR the least. Department explains pay far better than experience does.</p></div>
<div class="card"><h2>Attrition rate by department</h2><div id="c2"></div><p class="why"><b>What it shows:</b> IT and Finance lose about 1 in 5 employees, twice the rate of Operations. These teams need a retention review.</p></div>
<div class="card"><h2>Salary distribution</h2><div id="c3"></div><p class="why"><b>What it shows:</b> Most employees earn 25,000 to 90,000 a month; a smaller group of high earners (mainly IT) stretches the right side.</p></div>
<div class="card"><h2>Hiring trend: employees joined per year</h2><div id="c4"></div><p class="why"><b>What it shows:</b> Hiring peaked in 2018 and has stayed lower since. Compare departments with the filter.</p></div>
<div class="card"><h2>Performance rating distribution</h2><div id="c5"></div><p class="why"><b>What it shows:</b> Ratings are spread evenly from 1 to 5, so ratings do not separate strong and weak performers well.</p></div>
<div class="card"><h2>Attrition rate: overtime vs no overtime</h2><div id="c6"></div><p class="why"><b>What it shows:</b> Employees who work overtime leave at a similar rate, so overtime is not a clear driver of attrition.</p></div>
</section></main>
<footer>Charts are drawn from hr_data_clean.csv. Use the department filter above to explore. Dashed line = company average.</footer>
<script>
const D=/*DATA*/;
const N=D.d.length,NS='http://www.w3.org/2000/svg';
const mean=a=>a.length?a.reduce((x,y)=>x+y,0)/a.length:0;
const med=a=>{if(!a.length)return 0;const b=[...a].sort((x,y)=>x-y),m=b.length>>1;return b.length%2?b[m]:(b[m-1]+b[m])/2};
const fmt=n=>Math.round(n).toLocaleString('en-IN');
const pct=a=>mean(a)*100;
function svg(id,w,h){const el=document.getElementById(id);el.innerHTML='';const s=document.createElementNS(NS,'svg');s.setAttribute('viewBox','0 0 '+w+' '+h);el.appendChild(s);return s}
function add(s,t,a,txt){const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);if(txt!=null)e.textContent=txt;s.appendChild(e);return e}
function frame(s,W,H,L,T,R,B,max,o){
  const ph=H-T-B;
  for(let i=0;i<=4;i++){const v=max*i/4,y=T+ph-ph*i/4;
    add(s,'line',{x1:L,x2:W-R,y1:y,y2:y,stroke:'#e5e7eb'});
    add(s,'text',{x:L-6,y:y+4,'text-anchor':'end','font-size':11,fill:'#6b7280'},(o.yfmt||fmt)(v))}
  add(s,'text',{x:14,y:T+ph/2,'font-size':11,fill:'#374151','text-anchor':'middle',transform:'rotate(-90 14 '+(T+ph/2)+')'},o.yTitle||'');
  add(s,'text',{x:(L+W-R)/2,y:H-6,'font-size':11,fill:'#374151','text-anchor':'middle'},o.xTitle||'');
  if(o.ref!=null){const y=T+ph-ph*o.ref/max;
    add(s,'line',{x1:L,x2:W-R,y1:y,y2:y,stroke:'#374151','stroke-dasharray':'5 4'});
    add(s,'text',{x:W-R,y:y-4,'text-anchor':'end','font-size':11,fill:'#374151'},o.refLabel||'')}
  if(o.note)add(s,'text',{x:W-R,y:T+8,'text-anchor':'end','font-size':11,fill:'#374151','font-weight':'bold'},o.note);
  return ph}
function nice(m){const q=m/4,p=Math.pow(10,Math.floor(Math.log10(q))),r=q/p;return 4*p*(r<=1?1:r<=2?2:r<=2.5?2.5:r<=5?5:10)}
function bars(id,labels,vals,o){
  const W=480,H=270,L=66,T=22,R=12,B=52,s=svg(id,W,H);
  const max=o.max||nice(Math.max(...vals,o.ref||0,1)*1.1),ph=frame(s,W,H,L,T,R,B,max,o);
  const bw=(W-L-R)/vals.length;
  vals.forEach((v,i)=>{const h=ph*v/max,x=L+i*bw+bw*(o.gap==null?.18:o.gap),w=bw*(1-2*(o.gap==null?.18:o.gap));
    const c=add(s,'rect',{x:x,y:T+ph-h,width:w,height:h,fill:o.colors?o.colors[i]:o.color,rx:2});
    add(c,'title',{},labels[i]+': '+(o.yfmt||fmt)(v));
    if(o.vals!==false&&(vals.length<=8))add(s,'text',{x:x+w/2,y:T+ph-h-5,'text-anchor':'middle','font-size':11,fill:'#1f2937','font-weight':'bold'},(o.yfmt||fmt)(v));
    if(!o.every||i%o.every===0)add(s,'text',{x:x+w/2,y:T+ph+15,'text-anchor':'middle','font-size':11,fill:'#374151'},labels[i])})}
function line(id,xs,ys,o){
  const W=480,H=270,L=66,T=22,R=16,B=52,s=svg(id,W,H);
  const max=nice(Math.max(...ys,1)*1.15),ph=frame(s,W,H,L,T,R,B,max,o),n=xs.length;
  const X=i=>L+(W-L-R)*(n>1?i/(n-1):.5),Y=v=>T+ph-ph*v/max;
  add(s,'polyline',{points:ys.map((v,i)=>X(i)+','+Y(v)).join(' '),fill:'none',stroke:'#2f5496','stroke-width':2.5});
  const pk=ys.indexOf(Math.max(...ys));
  ys.forEach((v,i)=>{add(s,'circle',{cx:X(i),cy:Y(v),r:i===pk?5:3.5,fill:i===pk?'#c00000':'#2f5496'});
    if(i%2===0)add(s,'text',{x:X(i),y:T+ph+15,'text-anchor':'middle','font-size':11,fill:'#374151'},xs[i])});
  add(s,'text',{x:X(pk),y:Y(ys[pk])-9,'text-anchor':'middle','font-size':11,'font-weight':'bold',fill:'#c00000'},'Peak: '+xs[pk]+' ('+ys[pk]+')')}
const sel=document.getElementById('dept');
['All departments',...D.depts].forEach((t,i)=>{const o=document.createElement('option');o.value=i-1;o.textContent=t;sel.appendChild(o)});
function render(){
  const f=+sel.value,idx=[];for(let i=0;i<N;i++)if(f<0||D.d[i]===f)idx.push(i);
  const g=k=>idx.map(i=>D[k][i]);
  const k=[['Employees',fmt(idx.length),''],['Average salary (INR / month)',fmt(mean(g('s'))),''],['Attrition rate',pct(g('a')).toFixed(1)+'%','r'],
    ['Average performance (1-5)',mean(g('p')).toFixed(2),''],['Average job satisfaction (1-4)',mean(g('j')).toFixed(2),'']];
  document.getElementById('kpis').innerHTML=k.map(x=>'<div class="kpi '+x[2]+'"><span>'+x[0]+'</span><b>'+x[1]+'</b></div>').join('');
  const per=D.depts.map((_,j)=>{const r=[];for(let i=0;i<N;i++)if(D.d[i]===j)r.push(i);return r});
  const col=(c)=>D.depts.map((_,j)=>f<0||f===j?c:'#b8c2d6');
  bars('c1',D.depts,per.map(r=>med(r.map(i=>D.s[i]))),{color:'#2f5496',colors:col('#2f5496'),yTitle:'Median salary (INR)',xTitle:'Department'});
  bars('c2',D.depts,per.map(r=>pct(r.map(i=>D.a[i]))),{colors:col('#c00000'),yfmt:v=>v.toFixed(1)+'%',ref:pct(D.a),refLabel:'Company avg '+pct(D.a).toFixed(1)+'%',yTitle:'Attrition rate (%)',xTitle:'Department'});
  const lo=20000,bw=10000,nb=15,h=Array(nb).fill(0);g('s').forEach(v=>{h[Math.min(nb-1,Math.floor((v-lo)/bw))]++});
  bars('c3',h.map((_,i)=>(lo+i*bw)/1000+'k'),h,{color:'#2f5496',gap:.03,every:2,vals:false,yTitle:'Employees',xTitle:'Monthly salary (INR, bin start)',note:'Median: '+fmt(med(g('s')))});
  const ys=[...new Set(D.y)].sort(),cnt=ys.map(y=>g('y').filter(v=>v===y).length);
  line('c4',ys,cnt,{yTitle:'Employees joined',xTitle:'Join year'});
  const pr=[1,2,3,4,5];bars('c5',pr,pr.map(r=>g('p').filter(v=>v===r).length),{color:'#7030a0',yTitle:'Employees',xTitle:'Performance rating (1 = low, 5 = high)'});
  const ot=[0,1].map(v=>pct(idx.filter(i=>D.o[i]===v).map(i=>D.a[i])));
  bars('c6',['No overtime','Overtime'],ot,{colors:['#70ad47','#c00000'],yfmt:v=>v.toFixed(1)+'%',ref:pct(g('a')),refLabel:'Avg '+pct(g('a')).toFixed(1)+'%',yTitle:'Attrition rate (%)',xTitle:'Overtime status',gap:.28});
}
sel.addEventListener('change',render);render();
</script></body></html>"""

html = TEMPLATE.replace("/*DATA*/", json.dumps(data, separators=(",", ":")))
open("hr_dashboard.html", "w", encoding="utf-8").write(html)
print("Saved hr_dashboard.html -", len(html) // 1024, "KB. Open it in your browser.")
