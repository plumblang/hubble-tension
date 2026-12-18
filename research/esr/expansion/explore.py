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


def data(folder):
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
                        chi=float(row["chi2"]),
                        lya=reference[key] + float(changes[name][key + "_lya"]),
                        Q=float(row["Q"]),
                        rate=np.round(t[0] / m.evaluate(z, t)[0], 5).tolist(),
                        age=m.elapsed(t) * 1000,
                        step=1000 * float(row["step"]),
                    )
        panels.append([entries[k] for k in LABELS])
    return panels


def main():
    p = argparse.ArgumentParser()
    p.add_argument("file", type=Path)
    p.add_argument("--results", type=Path, default=HERE / "results")
    a = p.parse_args()
    if a.file.suffix != ".html":
        raise ValueError("supply an HTML output file")
    a.file.write_text(
        HTML.replace(
            "__PANELS__",
            json.dumps(data(a.results), allow_nan=False, separators=(",", ":")),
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
#plot{height:164px;width:100%;display:block;overflow:visible}svg text{font:12px var(--font-sans,system-ui);fill:var(--sub)}
#takeaway{min-height:39px;font-size:13px;margin:6px 0}#info{font-size:13px}
.legend{display:flex;gap:12px;flex-wrap:wrap;font-size:12px;color:var(--sub)}.legend span:before{content:"";display:inline-block;width:15px;border-top:2px solid var(--focus);vertical-align:middle;margin-right:5px}
.legend span:first-child:before{border-top:2px dashed var(--sub)}
label{display:flex;align-items:center;gap:12px;font-size:13px;margin-top:2px}input{flex:1;min-width:60px;accent-color:var(--focus)}
#z{min-width:49px;text-align:right}.strip{display:flex;justify-content:space-between;flex-wrap:wrap;gap:5px;margin-top:4px}
@media(max-width:520px){.row{grid-template-columns:76px 1fr 40px 44px 43px 46px;font-size:12px;gap:4px;padding:5px 3px}.keys{font-size:11px}.choice button{font-size:12px;padding:4px 8px}.caption{display:none}#takeaway{min-height:57px}.head{gap:6px}#info{font-size:12px}.legend{gap:8px}}
</style></head>
<body><main>
<div class="head"><h2>Does extra flexibility help?</h2><div class="choice" aria-label="Supernova calibration"><button id="base" aria-pressed="true">Shared zero point</button><button id="step" aria-pressed="false">Allow offset</button></div></div>
<p class="small">1,820 light curves · 15 correlated clocks · 13 BAO coordinates with a free ruler scale</p>
<div class="row keys"><span>History</span><span style="text-align:left;grid-column:span 2">χ² saved</span><span>ΔQ</span><span>Δt <span class="caption">in </span>Myr</span><span>Lyα χ²</span></div>
<div id="table"></div>
<p class="small">More χ² saved means a better fit. Negative ΔQ favours the alternative after complexity costs. Δt spans z = 1.8 to 2.2. The last column tests predictions for two Lyα measurements left out of the fit. Lower is better.</p>
<p id="takeaway" aria-live="polite"></p>
<div class="line"></div>
<div class="head"><h2>Expansion relative to ΛCDM</h2><div class="legend"><span>ΛCDM</span><span id="chosen">Square root</span></div></div>
<p class="small">Select a history above, then move the redshift slider. The band marks the clock interval.</p>
<svg id="plot" role="img" aria-label="Percent change in the fitted expansion rate against redshift, relative to the matching reference fit"></svg>
<label for="slider">Redshift <input type="range" id="slider" min="0" max="250" step="1" value="200"><output id="z" for="slider"></output></label>
<div id="info" class="strip" aria-live="polite"></div>
<p class="small" id="clock"></p>
</main><script>
const panels=__PANELS__, el=id=>document.getElementById(id), signed=(x,n=2)=>(x<0?"−":x>0?"+":"")+Math.abs(x).toFixed(n);
let mode=0,pick=5;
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
 graph();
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
el("slider").oninput=graph; window.addEventListener("resize",graph);draw();
</script></body></html>"""

if __name__ == "__main__":
    main()
