"""Render a self-contained comparison from the archived or a fresh set of fits."""

import argparse
import csv
import json
from pathlib import Path

import numpy as np

from histories import menu
from monotone import forms
from observations import HERE

LABELS = {
    "lcdm": "ΛCDM",
    "cpl": "CPL",
    "p1_34": "Quadratic",
    "b4_05_12345": "Quintic",
    "b5_12_123456789abc": "Degree 12",
    "p2_17": "Square root",
    "p1_148": "Mixed cubic",
}


def sampling_ranges(folder):
    limits = {}
    for stem, column in (("sampling", "edge_Myr"), ("sampling_caps", "fine_outer")):
        with (folder / (stem + ".csv")).open() as f:
            for r in csv.DictReader(f):
                if r["model"] not in LABELS:
                    continue
                key = (
                    r["panel"],
                    r["model"],
                    r.get("cap", "none"),
                    r["operator"],
                    r["sign"],
                )
                if key in limits or not r[column]:
                    raise ValueError("missing or duplicate sampling edge", key)
                limits[key] = float(r[column])
    return {
        (panel, model): [
            [
                [limits[panel, model, cap, op, sign] for sign in ("-1", "1")]
                for op in ("omit", "point", "window")
            ]
            for cap in ("none", "3", "2")
        ]
        for panel in ("des", "des_step")
        for model in LABELS
    }


def data(folder):
    spans = sampling_ranges(folder)
    models = {**menu(), **forms()}
    z = np.arange(251) / 100
    with (folder / "heldout.csv").open() as f:
        reference = {
            r["panel"]: float(r["conditional_chi2"])
            for r in csv.DictReader(f)
            if r["omit"] == "lya" and r["rule"] == "lcdm"
        }
    with (folder / "transfer.csv").open() as f:
        changes = {r["model"]: r for r in csv.DictReader(f) if r["model"] in LABELS}
    panels = []
    for key in ("des", "des_step"):
        entries = {}
        for sub, prefix in (("fits", "p"), ("roots", "b")):
            with (folder / sub / (key + ".csv")).open() as f:
                for row in csv.DictReader(f):
                    name = row["model"]
                    if name not in LABELS:
                        continue
                    m = models[name]
                    t = np.array(
                        [float(row["h"])]
                        + [float(row[prefix + str(i)]) for i in range(1, int(row["k"]))]
                    )
                    entries[name] = dict(
                        name=LABELS[name],
                        spans=spans[key, name],
                        chi=float(row["chi2"]),
                        lya=reference[key] + float(changes[name][key + "_lya"]),
                        Q=float(row["Q"]),
                        rate=np.round(t[0] / m.evaluate(z, t)[0], 5).tolist(),
                        age=m.elapsed(t) * 1000,
                        step=1000 * float(row["step"]),
                    )
        panels.append([entries[k] for k in LABELS])
    return panels


def clocks(folder):
    with (folder / "age_disks.csv").open() as f:
        disks = {
            (r["panel"], r["model"]): (
                float(r["h_lo"]),
                float(r["h_hi"]),
                r["status"] in ("scale", "refit"),
            )
            for r in csv.DictReader(f)
        }
    with (folder / "age_matches.csv").open() as f:
        table = list(csv.DictReader(f))
    return [
        [
            [
                LABELS.get(row["model"], ""),
                float(row["H0"]),
                1000 * float(row["dt_Gyr"]),
                float(row["optimum"]),
                float(row["clock_weight"]),
                *disks[key, row["model"]],
            ]
            for row in table
            if row["panel"] == key
        ]
        for key in ("des", "des_step")
    ]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("file", type=Path)
    p.add_argument("--results", type=Path, default=HERE / "results")
    a = p.parse_args()
    if a.file.suffix != ".html":
        raise ValueError("supply an HTML output file")

    def serialize(value):
        return json.dumps(value, allow_nan=False, separators=(",", ":"))

    a.file.write_text(
        HTML.replace("__PANELS__", serialize(data(a.results))).replace(
            "__CLOCKS__", serialize(clocks(a.results))
        )
    )


HTML = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Expansion fits and a relative calibration shift</title>
<style>
:root{color-scheme:light dark;--ink:var(--foreground,CanvasText);--sub:color-mix(in srgb,var(--ink) 67%,transparent);--edge:var(--border,color-mix(in srgb,var(--ink) 17%,transparent));--focus:var(--chart-1,#167fa4);--alt:var(--chart-2,#21875f);--bad:var(--chart-4,#bd7824)}
*{box-sizing:border-box}body{margin:0;font:14px/1.45 var(--font-sans,system-ui);color:var(--ink);font-variant-numeric:tabular-nums}
main{max-width:810px;margin:auto}p{margin:.4rem 0}.head{display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:8px}
h2{font-size:16px;font-weight:640;margin:0}button{font:inherit;color:inherit;cursor:pointer;appearance:none;border:0;background:none}
.choice{display:flex;gap:3px;border:1px solid var(--edge);border-radius:var(--radius,9px);padding:3px;font-size:13px}
.choice button{padding:5px 10px;border-radius:calc(var(--radius,9px) - 2px)}
.choice button[aria-pressed=true]{background:var(--secondary,color-mix(in srgb,var(--ink) 11%,transparent));font-weight:650}
.row{display:grid;width:100%;gap:8px;align-items:center;grid-template-columns:98px minmax(32px,1fr) 51px 62px 74px 66px;min-height:34px;text-align:right;padding:4px 5px;border-radius:5px}
.row>:first-child{text-align:left;white-space:nowrap}.keys{font-size:12px;color:var(--sub);min-height:25px}
.row[aria-pressed=true]{background:color-mix(in srgb,var(--focus) 10%,transparent);font-weight:625}
.row:focus-visible,.choice button:focus-visible{outline:2px solid var(--focus)}.row:disabled{cursor:default;opacity:1}.row:not(:disabled):hover{background:color-mix(in srgb,var(--focus) 7%,transparent)}
.track{height:10px;position:relative;background:color-mix(in srgb,var(--ink) 5%,transparent);border-radius:2px}
.track:before{content:"";position:absolute;left:6.25%;top:-3px;height:16px;border-left:1px solid var(--sub)}
.track i{display:block;position:absolute;height:100%;border-radius:2px;background:var(--focus)}
.small{color:var(--sub);font-size:12px}.line{margin:13px 0 11px;border-top:1px solid var(--edge)}
#support,#plot,#retained{height:164px;width:100%;display:block;overflow:visible}svg text{font:12px var(--font-sans,system-ui);fill:var(--sub)}
#takeaway{min-height:39px;font-size:13px;margin:6px 0}#info,#costs{font-size:13px}
.legend{display:flex;gap:12px;flex-wrap:wrap;font-size:12px;color:var(--sub)}.legend span:before{content:"";display:inline-block;width:15px;border-top:2px solid var(--focus);vertical-align:middle;margin-right:5px}
#expansion .legend span:first-child:before{border-top:2px dashed var(--sub)}
#times .legend span:last-child:before{border-top:2px dashed var(--alt)}
#times .legend{justify-content:space-between;gap:6px}
#times input{margin:0}#sampling .legend span:last-child:before{border-color:var(--alt)}
#cap{font:inherit;line-height:1.4;padding:4px 6px;background:var(--secondary,Canvas);color:inherit;border:1px solid var(--edge);border-radius:6px}
#sampling .head{gap:4px;margin:6px 0 2px}#sampling label{font-size:12px;gap:6px}
#support{height:181px}#support text{font-variant-numeric:tabular-nums}
@media(max-width:465px){#support text{font-size:11px}#sampling .head{gap:6px 16px}#sampling label{margin-top:0}}
label{display:flex;align-items:center;gap:12px;font-size:13px;margin-top:2px}input{flex:1;min-width:60px;accent-color:var(--focus)}
#z,#duration{min-width:49px;text-align:right}.strip{display:flex;justify-content:space-between;flex-wrap:wrap;gap:5px;margin-top:4px}
@media(max-width:520px){.row{grid-template-columns:76px 1fr 40px 44px 43px 46px;font-size:12px;gap:4px;padding:5px 3px}.keys{font-size:11px}.choice button{font-size:12px;padding:4px 8px}.caption{display:none}#takeaway{min-height:57px}.head{gap:6px}#info,#costs{font-size:12px}.legend{gap:8px}}
</style></head>
<body><main>
<div class="head"><h2>Does extra flexibility help?</h2><div class="choice" aria-label="Supernova calibration"><button id="base" aria-pressed="true">Shared zero point</button><button id="step" aria-pressed="false">Allow offset</button></div></div>
<p class="small">1,820 light curves · 15 correlated clocks · 13 BAO coordinates with a free ruler scale</p>
<div class="row keys"><span>History</span><span style="text-align:left;grid-column:span 2">χ² saved</span><span>ΔQ</span><span>Δt <span class="caption">in </span>Myr</span><span>Lyα χ²</span></div>
<div id="table"></div>
<p class="small">Select any alternative. Positive χ² saved means a better fit. Negative ΔQ favours the alternative after complexity costs. Δt spans z = 1.8 to 2.2. The last column scores two Lyα measurements omitted from a separate refit. Lower is better.</p>
<p id="takeaway" aria-live="polite"></p>
<div class="line"></div>
<div class="head"><h2>What could a clock tell us?</h2><div class="choice" aria-label="Chart"><button id="gaps" aria-pressed="true">Sampling</button><button id="ages" aria-pressed="false">Exact time</button><button id="rates" aria-pressed="false">Expansion rate</button></div></div>
<div id="sampling">
<p class="small">Fix each fit’s rates and distances at z = 1.484 and 2.33. How much could the elapsed time from z = 2.2 to 1.8 still change if H varies between those redshifts?</p>
<div class="head"><div class="legend"><span>ΛCDM</span><span id="sampleName"></span></div>
<label>Allowed H(z)<select id="cap"><option value="0">Nondecreasing</option><option value="1">Log slope 0 to 3</option><option value="2">Log slope 0 to 2</option></select></label></div>
<svg id="support" role="img" aria-label="Possible elapsed time in Myr for nondecreasing expansion histories agreeing at the measured locations"></svg>
<p id="compare" class="small" aria-live="polite"></p>
<p class="small">These ranges include no measurement noise. Separately, matching for dust changed three of four JWST galaxy pairs and moved the stellar age contrast by 198–229 Myr.</p>
</div>
<div id="times" hidden>
<p class="small">Assume an exact time from z = 2.2 to 1.8. Adjust H₀ alone. Count shapes within 9 χ² of their fits, then apply the five maser distance intervals and velocity budget.</p>
<div class="legend"><span id="train"></span><span id="anchored"></span></div>
<svg id="retained" role="img" aria-label="Fraction of passing shapes matching an assumed time in Myr within the additional chi-squared budget"></svg>
<label for="age">Time <input type="range" id="age" min="500" max="800" step="1" value="680"><output id="duration" for="age"></output></label>
<div class="strip" id="costs" aria-live="polite"></div>
<p class="small" id="explain"></p>
</div>
<div id="expansion" hidden>
<div class="head" style="margin-top:9px"><span>Expansion relative to ΛCDM</span><div class="legend"><span>ΛCDM</span><span id="chosen">Square root</span></div></div>
<p class="small">Select a history above, then move the redshift slider. The band marks the clock interval.</p>
<svg id="plot" role="img" aria-label="Percent change in the fitted expansion rate against redshift, relative to the matching reference fit"></svg>
<label for="slider">Redshift <input type="range" id="slider" min="0" max="250" step="1" value="200"><output id="z" for="slider"></output></label>
<div id="info" class="strip" aria-live="polite"></div>
<p class="small" id="clock"></p>
</div></main><script>
const panels=__PANELS__, el=id=>document.getElementById(id), signed=(x,n=2)=>(x<0?"−":x>0?"+":"")+Math.abs(x).toFixed(n);
let mode=0,pick=5;
const clocks=__CLOCKS__;
function fitAt(row,t){
 const [name,h,time,best,w,lo,hi]=row,H=h*time/t;
 return {name,H,disks:H>=lo&&H<=hi,cost:H<40||H>110?Infinity:Math.max(0,w*((H-best)**2-(h-best)**2))};
}
const counts=clocks.map(rows=>Array.from({length:301},(_,i)=>rows.filter(row=>fitAt(row,i+500).cost<=9).length));
const anchors=clocks.map(rows=>Array.from({length:301},(_,i)=>rows.filter(row=>{const test=fitAt(row,i+500);return test.cost<=9&&test.disks;}).length));
function view(id){
 for(const [button,plot] of [["gaps","sampling"],["ages","times"],["rates","expansion"]]){
  el(button).setAttribute("aria-pressed",button===id);
  el(plot).hidden=button!==id;
 }
 renderPlot();
}
function sampling(){
 const svg=el("support"), width=Math.max(235,svg.getBoundingClientRect().width);
 const compact=width<450, left=compact?91:128, right=width-(compact?78:100), level=+el("cap").value;
 const p=[panels[mode][0],panels[mode][pick]], labels=compact?["No clock","Point rate","Time window"]:["No clock inside","H at z = 1.965","Two-bin time"];
 el("sampleName").textContent=p[1].name;
 const all=panels.flatMap(set=>set.flatMap(row=>row.spans[level].flat()));
 const step=compact?40:20, lo=20*Math.floor(Math.min(...all)/20),hi=20*Math.ceil(Math.max(...all)/20);
 const X=t=>left+(right-left)*(t-lo)/(hi-lo);
 let lines="";
 for(let t=lo;t<=hi;t+=step){
  lines+=`<line x1="${X(t)}" x2="${X(t)}" y1="4" y2="151" stroke="var(--edge)"/><text x="${X(t)}" text-anchor="middle" y="170">${t}</text>`;
 }
 for(let j=0;j<3;j++){
  let y=25+51*j;
  lines+=`<text x="0" y="${y+4}">${labels[j]}</text>`;
  p.forEach((row,i)=>{
   const [a,b]=row.spans[level][j], h=y+(i?9:-9), color=i?"var(--alt)":"var(--focus)";
   lines+=`<line x1="${X(a)}" x2="${X(b)}" y1="${h}" y2="${h}" stroke="${color}" stroke-width="6" stroke-linecap="round"/><text y="${h+4}" x="${width-1}" text-anchor="end">${a.toFixed(1)}–${b.toFixed(1)}</text>`;
  });
 }
 svg.innerHTML=lines+`<text x="${width-1}" y="170" text-anchor="end">Myr</text>`;
 const spans=p[1].spans[level].map(([a,b])=>(b-a).toFixed(1));
 el("compare").textContent=`Matching the ${p[1].name} predictions leaves a range of ${spans[1]} Myr with an exact rate and ${spans[2]} Myr with exact elapsed time over the reconstructed z = 1.825–2.069 window. These are two uses of the same galaxies.`+(level?" The cap applies to d ln H / d ln(1+z).":"");
}
function renderPlot(){
 if(!el("sampling").hidden){sampling();return}
 if(el("times").hidden){graph();return}
 const points=counts[mode], disks=anchors[mode], rows=clocks[mode], t=+el("age").value;
 const svg=el("retained"), width=Math.max(235,svg.getBoundingClientRect().width),X=i=>43+(width-63)*i/300,Y=n=>134-119*n/rows.length;
 const first=points.indexOf(rows.length),last=points.lastIndexOf(rows.length);
 let lines=`<rect x="${X(first)}" y="10" width="${X(last)-X(first)}" height="124" fill="var(--focus)" opacity=".09"/>`;
 for(const n of [0, .25, .5, .75, 1]){
  const y=Y(n*rows.length);
  lines+=`<line x1="43" x2="${X(300)}" y1="${y}" y2="${y}" stroke="var(--edge)"/><text x="36" text-anchor="end" y="${y+4}">${n*100}%</text>`;
 }
 for(let i=0;i<=300;i+=width<410?75:50) lines+=`<text x="${X(i)}" text-anchor="middle" y="155">${i+500}</text>`;
 lines+=`<polyline points="${points.map((n,i)=>X(i)+","+Y(n)).join(" ")}" fill="none" stroke="var(--focus)" stroke-width="2.4" stroke-linejoin="round"/><line x1="${X(t-500)}" x2="${X(t-500)}" y1="10" y2="134" stroke="var(--sub)" opacity=".65"/><circle cx="${X(t-500)}" cy="${Y(points[t-500])}" r="4.4" fill="var(--focus)" />`;
 lines+=`<polyline points="${disks.map((n,i)=>X(i)+","+Y(n)).join(" ")}" fill="none" stroke="var(--alt)" stroke-width="2.3" stroke-dasharray="5 3" stroke-linejoin="round"/><circle cx="${X(t-500)}" cy="${Y(disks[t-500])}" r="4" fill="var(--alt)" />`;
 el("train").textContent=`Training data · ${points[t-500]} of ${rows.length}`;
 el("anchored").textContent=`With masers · ${disks[t-500]} of ${rows.length}`;
 svg.innerHTML=lines;
 el("duration").value=t+" Myr";
 const selected=panels[mode][pick].name;
 const summary=["ΛCDM",selected].map(name=>{
  const r=fitAt(rows.find(row=>row[0]===name),t);
  return `<span>${name} H₀ <b>${r.H.toFixed(2)}</b> · +${r.cost.toFixed(2)} χ²</span>`;
 });
 el("costs").innerHTML=summary.join("");
 el("explain").textContent=`Every passing shape can match ${500+first}–${500+last} Myr before masers. H₀ is in km/s/Mpc. ${t===680?`Refitting the shapes at this illustrative time raises the count with masers to ${rows.filter(row=>row[7]).length}.`:"Changing the shape can recover some failures."} No new clock was measured.`;
}
el("age").oninput=renderPlot;
el("cap").onchange=renderPlot;
for(const id of ["gaps","ages","rates"])el(id).onclick=()=>view(id);
function choose(i){pick=i; draw();el("r"+i).focus({preventScroll:true})}
function update(i){mode=i;draw()}
el("step").onclick=()=>update(1);el("base").onclick=()=>update(0);
function draw(){
 const p=panels[mode], ref=p[0];
 el("base").setAttribute("aria-pressed",mode===0);el("step").setAttribute("aria-pressed",mode===1);
 el("table").innerHTML=p.map((q,i)=>{
  const gain=ref.chi-q.chi, score=q.Q-ref.Q, width=Math.abs(gain)*6.25;
  return `<button class="row" ${i===0?"disabled":""} id="r${i}" aria-pressed="${i===pick}" onclick="choose(${i})"><span>${q.name}</span><span class="track"><i style="left:${6.25-Math.max(0,-gain)*6.25}%;width:${width}%;background:var(${gain<0?"--bad":"--focus"})"></i></span><span>${i?signed(gain):"0"}</span><span>${i?signed(score):"0"}</span><span>${q.age.toFixed(1)}</span><span>${q.lya.toFixed(2)}</span></button>`;
 }).join("");
 const q=p[pick];
 const offset=mode?"Each fit allows a legacy offset. "+q.name+" fits "+signed(q.step/1000,3)+" mag.":"All light curves share one zero point.";
 el("takeaway").textContent=offset+" "+q.name+" predicts the omitted Lyα pair "+(q.lya>ref.lya?"worse":"better")+" than ΛCDM by "+Math.abs(q.lya-ref.lya).toFixed(2)+" in χ².";
 renderPlot();
}
function graph(){
 const p=panels[mode],ref=p[0],q=p[pick], j=+el("slider").value, diff=q.rate.map((v,i)=>100*(v/ref.rate[i]-1));
 const svg=el("plot"), width=Math.max(235,svg.getBoundingClientRect().width),X=i=>43+(width-60)*i/250;
 const max=Math.max(...panels.flatMap(series=>series[pick].rate.map((v,i)=>100*Math.abs(v/series[0].rate[i]-1)))), step=[.5,1,1.5,2.5,5,10,15,20,25,50].find(s=>2*s>=max)||Math.ceil(max/2), top=2*step;
 const Y=x=>76-60*x/top;
 let lines=`<rect x="${X(180)}" width="${X(220)-X(180)}" y="10" height="129" fill="var(--focus)" opacity=".09"/>`;
 for(const n of [-2,-1,0,1,2]){
  const y=Y(n*step);
  lines+=`<line x1="43" x2="${X(250)}" y1="${y}" y2="${y}" stroke="${n?"var(--edge)":"var(--sub)"}" stroke-dasharray="${n?"0":"4 4"}"/><text x="36" text-anchor="end" y="${y+4}">${n*step}%</text>`;
 }
 for(let i=0;i<=250;i+=50) lines+=`<text x="${X(i)}" text-anchor="middle" y="156">${i/100}</text>`;
 lines+=`<polyline points="${diff.map((d,i)=>X(i)+","+Y(d)).join(" ")}" fill="none" stroke="var(--focus)" stroke-width="2.4" stroke-linejoin="round"/><line x1="${X(j)}" x2="${X(j)}" y1="10" y2="139" stroke="var(--sub)" opacity=".65"/><circle cx="${X(j)}" cy="${Y(diff[j])}" r="4.4" fill="var(--focus)" />`;
 svg.innerHTML=lines; el("chosen").textContent=q.name;el("z").value=(j/100).toFixed(2);
 el("info").innerHTML=`<span>ΛCDM <b>${ref.rate[j].toFixed(2)}</b></span><span>${q.name} <b>${q.rate[j].toFixed(2)}</b> km/s/Mpc</span><span>Difference <b>${signed(diff[j])}%</b></span>`;
 el("clock").textContent="Fitted time difference "+signed(q.age-ref.age,1)+" Myr. For scale, adding a dust match replaced three galaxies and reduced the JWST stellar age difference by 227 Myr in GALAXEV. These are exploratory fits.";
}
el("slider").oninput=graph; window.addEventListener("resize",renderPlot);draw();
</script></body></html>"""

if __name__ == "__main__":
    main()
