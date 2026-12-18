"""Build a portable, offline figure from the published numerical tables."""

import csv
import json
import sys
from pathlib import Path


def chart(out):
    def table(name):
        with (out / (name + ".csv")).open() as f:
            return list(csv.DictReader(f))

    def at(rows, **fields):
        (r,) = [r for r in rows if all(r[k] == v for k, v in fields.items())]
        return r

    data = []
    keypair = table("points")
    for k, name in [
        ("dr2_narrow", "DESI DR2 · narrow"),
        ("dr2", "DESI DR2 · standard"),
        ("dr1_fs_bao", "DESI DR1 · shape + BAO"),
        ("dr16_bao", "eBOSS · BAO"),
        ("dr16_plus", "eBOSS · shape + BAO"),
    ]:
        line = at(table("ratios"), data=k)
        preds = []
        for s in ["des_step", "des"]:
            ref = [
                at(keypair, training=s, model=tag, data=k)
                for tag in ["lcdm", "b4_05_12345"]
            ]
            preds.append([[float(r[j]) for r in ref] for j in ["R_native", "R_target"]])
        data.append(
            [
                name,
                " / ".join(format(float(line[x]), ".3f") for x in ("z_low", "z_high")),
                float(line["R"]),
                [
                    [float(line[t + "lo95"]), float(line[t + "hi95"])]
                    for t in ["", "target0to2_"]
                ],
                preds,
            ]
        )
    fit = table("accommodation")
    constrained = table("menu_refit")
    high = table("high_fit")
    cases = []
    for k, name in [
        ("lcdm", "ΛCDM"),
        ("cpl", "CPL"),
        ("p1_148", "Mixed cubic"),
        ("b4_05_12345", "Quintic"),
        ("b4_12_123456789abc", "Degree 12"),
        ("fluid", "Free power"),
    ]:
        views = []
        for s in ["des_step", "des"]:
            f = at(fit, sample=s, model=k)
            base = at(fit, sample=s, model="lcdm")
            panels = []
            for stage in (high, constrained, fit):
                row = at(stage, sample=s, model=k)
                null = at(stage, sample=s, model="lcdm")
                raw = float(f["old_chi2"])
                panels.append(
                    [
                        max(0.0, float(row["chi" if stage is high else "chi2"]) - raw),
                        raw - float(base["old_chi2"]),
                        float(row["Q"]) - float(null["Q"]),
                    ]
                )
            views.append(panels)
        cases.append([name, views])
    shapes = table("time_shapes")
    predictions = []
    for key in ("lcdm", "fluid"):
        r = at(shapes, law="continued", sample="des_step", model=key)
        predictions.append([float(r["high_Gyr"]), float(r["ratio"])])
    ages = []
    for tag, name, detail in [
        ("narrow_mock", "Narrow + split", "DR2, forest in 3 bins"),
        ("chain_mock", "Chains + split", "Rebuilt galaxy bins"),
        ("narrow", "Narrow", "DR2, one forest bin"),
        ("official", "DR2 standard", "One forest bin"),
        ("dr1", "DR1", "One forest bin"),
    ]:
        points = []
        for e in ("reported", "any"):
            age = at(
                table("time_projection"), panel=tag, policy="near", age="high", errors=e
            )
            ratio = at(table("time_ratio"), panel=tag, errors=e)
            points.append(
                [
                    [float(age["lower_Gyr"]), float(age["upper_Gyr"])],
                    [float(ratio["ratio_lo"]), float(ratio["ratio_hi"])],
                ]
            )
        ages.append([name, detail, points])
    limits = []
    for rule, value, name, note in [
        ("mean", "0.315", "Mean alone", "Any positive weights"),
        ("matched", "unlimited", "Fixed weights", "Slope can jump"),
        ("matched", "20", "Bend up to 20", "Fixed weights"),
        ("matched", "2", "Bend up to 2", "Fixed weights"),
        ("matched", "0", "Constant slope", "Within each bin"),
    ]:
        row = at(table("finite_bins"), rule=rule, omega_or_L=value)
        limits.append(
            [
                name,
                note,
                [
                    [float(row[l]), float(row[h])]
                    for l, h in [
                        ("R_min", "R_max"),
                        ("lo95", "hi95"),
                        ("worst_lo95", "worst_hi95"),
                    ]
                ],
            ]
        )
    envelope = table("radial_network")
    coverage = []
    for key, title in [
        ("all", "All reductions"),
        ("remove_pair", "Omit DR2 pair"),
        ("without_dr2", "Omit DR2"),
        ("remove_neighbourhood", "Omit both regions"),
        ("bc03", "Clocks alone"),
    ]:
        cases_by_scale = []
        for mode in ("contrasts", "free", "common"):
            r = at(
                envelope,
                panels=key,
                band="union95",
                slope="bounded",
                scale="free" if mode == "common" and key == "bc03" else mode,
            )
            cases_by_scale.append([int(r["n"]), float(r["low"]), float(r["high"])])
        coverage.append([title, cases_by_scale])
    experiments = table("resolving_totals")
    future = []
    for mock in ("des_step", "des"):
        pair = []
        for rule in ("matches", "overlaps"):
            r = at(experiments, mock=mock, rule=rule)
            pair.append(
                [
                    int(r[j])
                    for j in (
                        "specifications",
                        "before_any",
                        "any",
                        "both",
                        "embedded",
                        "open",
                    )
                ]
            )
        future.append(pair)
    return (
        PAGE.replace("/*RATIOS*/", json.dumps(data, ensure_ascii=False))
        .replace("/*COVERAGE*/", json.dumps(coverage, ensure_ascii=False))
        .replace("/*FUTURE*/", json.dumps(future, ensure_ascii=False))
        .replace("/*FITS*/", json.dumps(cases, ensure_ascii=False))
        .replace("/*AGES*/", json.dumps([ages, predictions], ensure_ascii=False))
        .replace("/*WINDOWS*/", json.dumps(limits, ensure_ascii=False))
    )


PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Which expansion rates can the data distinguish?</title>
<style>
:root {color-scheme: light dark; --ink:var(--foreground,light-dark(#19313f,#e3eef4)); --soft:color-mix(in srgb,var(--ink) 70%,transparent); --line:color-mix(in srgb,var(--ink) 16%,transparent); --blue:light-dark(#13627b,#72ceec); --amber:light-dark(#b34415,#ffad76); --dark:light-dark(#2650b2,#a5bdff); --hint:color-mix(in srgb,var(--blue) 8%,transparent)}
body{margin:0;color:var(--ink);font:14px/1.42 var(--font-sans,system-ui),sans-serif;font-variant-numeric:tabular-nums}
*{box-sizing:border-box} main{max-width:820px;margin:auto}h2,h3,p{margin:0} h2{font-size:1.21rem;letter-spacing:-.03em;line-height:1.25}p{color:var(--soft);font-size:.83rem}
nav,.tools, .legend{display:flex;gap:10px;align-items:center;flex-wrap:wrap}nav{border-bottom:1px solid var(--line);gap:19px;margin-bottom:15px}
button,select{cursor:pointer;color:inherit;background:transparent;line-height:1.2;font-weight:550;font-family:inherit}
button{padding:7px 0 9px;border:none;border-bottom:2px solid transparent;font-size:.86rem;color:var(--soft)}
button[aria-pressed=true]{color:var(--blue);border-color:var(--blue)}
.tools{margin:12px 0 5px;gap:8px}select{font-size:.79rem;padding:6px 8px;background-color:var(--card,light-dark(white,#253240));border:1px solid var(--line);border-radius:6px;max-width:100%}
.legend{font-size:.75rem;gap:18px;margin:13px 0 3px;color:var(--soft)}.legend>span{display:flex;gap:6px;align-items:center}
.dot,.square,.ring{display:inline-block;flex:none;width:9px;height:9px;background:var(--blue);border-radius:50%}.square{background:var(--amber);border-radius:1px;transform:rotate(45deg);width:8px;height:8px}.ring{background:var(--dark);border-radius:0}
.row{display:grid;grid-template-columns:31% auto 22%;align-items:center;gap:10px;border-bottom:1px solid var(--line);height:57px;font-size:.81rem;line-height:1.22}
.row b{font-weight:590} small{display:block;font-size:.72rem;color:var(--soft);padding-top:3px;letter-spacing:.002em}
span.num{text-align:right} .num b{font-size:.91rem;color:var(--blue)}.track{height:100%;position:relative}.tick{width:1px;position:absolute;top:0;bottom:0;background:var(--line)}
.bar{position:absolute;height:3px;border-radius:2px;top:calc(50% - 2px);background:var(--blue)}.bar:before,.bar:after{top:-3px;width:1.5px;content:"";height:9px;background:var(--blue);position:absolute}.bar:after{right:0}.bar:before{left:0}
.track i{position:absolute;margin-left:-4.5px;top:calc(50% - 5px)}.track .square{top:calc(50% + 4px);margin-left:-4px}.track .ring{top:calc(50% - 13px)}
.read{height:24px;border:0;color:var(--soft);font-size:.69rem}.mark{transform:translateX(-50%);position:absolute;bottom:3px}.focus{background:var(--hint)}
footer{margin-top:11px;line-height:1.48;color:var(--soft);font-size:.79rem}.extra{margin-top:8px}.sub{margin-top:6px}
.fit{grid-template-columns:26% auto 16% 15% 15%;height:46px;gap:6px}.fit strong{text-align:right;font-weight:550}.fill{border-radius:2px;background:var(--blue);height:9px;max-width:100%}.hdr{color:var(--soft);font-size:.73rem;height:39px;align-items:end;padding-bottom:6px}
@media(max-width:510px){nav{display:grid;grid-template-columns:repeat(3,1fr);row-gap:0!important}h2{font-size:1.09rem}.row{grid-template-columns:30% auto 29%;gap:4px;font-size:.73rem;height:62px}.legend{gap:10px;font-size:.68rem}.read{height:26px;font-size:.65rem}small{font-size:.635rem}.num b{font-size:.76rem}.fit{grid-template-columns:25% auto 15% 17% 15%;font-size:.7rem;height:45px}.hdr{font-size:.68rem}.tools{gap:5px}select{padding:5px;font-size:.72rem}nav{margin-bottom:12px;gap:14px}button{font-size:.79rem}}
</style></head>
<body><main>
<nav aria-label="View"><button aria-pressed="true" id="rates">Rate ratios</button><button aria-pressed="false" id="bins">Finite bins</button><button aria-pressed="false" id="refit">Refits</button><button aria-pressed="false" id="ages">Ages</button><button aria-pressed="false" id="coverage">Coverage</button><button aria-pressed="false" id="future">Forecast</button></nav>
<h2 id="head"></h2><p class="sub" id="sub"></p>
<div class="tools"><select aria-label="Redshifts" id="z"><option>Survey redshifts</option><option>Bound to 0.70 / 1.50</option></select>
<select aria-label="Previous supernova fits" id="cal"><option>Free legacy offset</option><option>Common calibration</option></select>
<select id="stage" hidden aria-label="Constraints on refits"><option>Through z = 2.81</option><option>57 checks to z = 2.5</option><option>First 23 checks</option></select>
<select id="span" hidden aria-label="Time interval"><option>Time from 2.2 to 1.8</option><option>Ratio of durations</option></select>
<select id="uncert" hidden aria-label="Time uncertainties"><option>Adopted covariances</option><option>Any correlation</option></select>
<select id="depend" aria-label="Treatment of survey correlations" hidden><option>Within-survey covariance</option><option>Any correlation</option><option>Any correlation · shared ruler</option></select>
<select id="mock" aria-label="Which simulated reference" hidden><option>ΛCDM · survey offset</option><option>ΛCDM · common calibration</option></select>
<select id="precision" aria-label="Mock measurement rule" hidden><option>Match central readings</option><option>Allow bands to overlap</option></select>
<select id="err" aria-label="Measurement uncertainty" hidden><option>Exact central values</option><option>95% · uncorrelated errors</option><option>95% · any correlation</option></select></div>
<div id="plot" aria-live="polite"></div>
<footer id="note"></footer>
</main>
<script>
const samples=/*RATIOS*/, families=/*FITS*/, limits=/*WINDOWS*/;
const $=id=>document.getElementById(id);
const [durations,clocks]=/*AGES*/;
const envelope=/*COVERAGE*/,experiments=/*FUTURE*/;
let coverage=false;
let future=false;
let ages=false;
let costs=false;\nlet windows=false;
const fixed=(x,k=3)=>x.toFixed(k), pct=x=>((x-.55)/.23*100)+'%', diff=x=>(x>0?'+':'')+fixed(x,2);
function show(){
  const t=$('z').selectedIndex,c=$('cal').selectedIndex;
  $('rates').setAttribute('aria-pressed',!costs&&!windows&&!ages&&!coverage&&!future);
  $('bins').setAttribute('aria-pressed',windows);
  $('err').hidden=!windows;
  $('cal').hidden=windows||ages||coverage||future;
  $('stage').hidden=!costs;
  $('ages').setAttribute('aria-pressed',ages);
  $('uncert').hidden=$('span').hidden=!ages;
  $('refit').setAttribute('aria-pressed',costs);
  $('z').hidden=costs||windows||ages||coverage||future;
  $('depend').hidden=!coverage;
  $('precision').hidden=$('mock').hidden=!future;
  $('coverage').setAttribute('aria-pressed',coverage);
  $('future').setAttribute('aria-pressed',future);
  if(coverage){
    const v=$('depend').selectedIndex;
    const pos=x=>((x-.42)/.62*100)+'%';
    $('head').textContent="Which observations constrain the ratio?";
    $('sub').textContent="Simultaneous 95% envelopes for H(0.70) / H(1.50), allowing a log slope of 0 to 2. Each row is a separate test.";
    let axis="",ticks="";
    for(const x of [.5,.7,.9]){
      ticks+='<span class="tick" style="left:'+pos(x)+'"></span>';
      axis+='<span class="mark" style="left:'+pos(x)+'">'+fixed(x,1)+'</span>';
    }
    let h='<div class="row read"><span>Inputs</span><div class="track">'+axis+'</div><span class="num">Ratio</span></div>';
    envelope.forEach(([name,values],i)=>{
      const [n,lo,hi]=values[v];
      h+='<div class="row '+(i?'':'focus')+'"><span><b>'+name+'</b><small>'+n+(v?' entries':' pairs')+'</small></span><div class="track">'+ticks+'<div class="bar" style="left:'+pos(lo)+';right:calc(100% - '+pos(hi)+')"></div></div><span class="num"><b>'+fixed(lo)+' – '+fixed(hi)+'</b></span></div>';
    });
    $('plot').innerHTML=h;
    $('note').textContent='Remove 0.706 and 1.490, all DR2 products, or every bin within 0.1 of either target. Clocks alone leave the full range allowed by the slope. '+(v===0?'Pairwise Gaussian contrasts use each reduction’s covariance.':v===1?'Each reduction can change scale independently.':'All BAO entries share one unknown scale.')+' The counts include overlapping data. A Bonferroni bound allows arbitrary dependence across reductions.';
    return;
  }
  if(future){
    const j=$('precision').selectedIndex;
    const [n,before,any,both,inside,open]=experiments[$('mock').selectedIndex][j];
    $('head').textContent="How many equations can imitate ΛCDM?";
    $('sub').textContent="Simulation with three mean inverse rates at z = 0.3, 1.7 and 2.7. The input is a fitted ΛCDM prediction.";
    let h='<div class="row read"><span>Test</span><div></div><span class="num">Of '+n+'</span></div>';
    for(const [title,detail,k,focus] of [['Fixed fits','Either calibration',before,0],['After refit','Either calibration',any,1],['After refit','Both calibrations',both,0],['Exact subset','Contains ΛCDM',inside,0]]){
      h+='<div class="row '+(focus?'focus':'')+'"><span><b>'+title+'</b><small>'+detail+'</small></span><div><div class="fill" style="width:'+(k/n*100)+'%"></div></div><span class="num"><b>'+k+'</b><small>'+fixed(100*k/n,0)+'%</small></span></div>';
    }
    $('plot').innerHTML=h;
    $('note').textContent='Each bin is 0.2 wide with a radius of 0.005 in log rate. '+(j?'Both model and reference may move in their bands.':'The simulated reading stays at its centre.')+' Allow one overall normalization and retain the earlier checks. '+(n-any-open)+' misses have conditional bounds. '+(open?'One is unresolved. ':'')+'The sets overlap and include near-duplicates. These are hypothetical readings.';
    return;
  }
  if(ages){
    const r=$('span').selectedIndex, u=$('uncert').selectedIndex;
    $('head').textContent=r?"How long are the two intervals relative to each other?":"How much time passed from z = 2.2 to 1.8?";
    $('sub').textContent=r?"Divide the duration from 2.2 to 1.8 by the duration from 1.5 to 0.7. The common radial ruler cancels.":"Use radial BAO and 9–10 nearby stellar clock measurements. The absolute ruler length stays free.";
    const pos=x=>(100*(r?(x-.15)/.12:(x-.3)/.94))+'%';
    let ticks='',axis='';
    for(const x of (r?[.16,.19,.22,.25]:[.4,.65,.9,1.15])){
      ticks+='<span class="tick" style="left:'+pos(x)+'"></span>';
      axis+='<span class="mark" style="left:'+pos(x)+'">'+fixed(x,2)+'</span>';
    }
    let h='<div class="legend"><span>Offset fits</span><span><i class="ring"></i>ΛCDM '+fixed(clocks[0][r],4)+'</span><span><i class="square"></i>Free power '+fixed(clocks[1][r],4)+'</span></div>';
    h+='<div class="row read"><span>BAO reduction</span><div class="track">'+axis+'</div><span class="num">95% '+(r?'range':'range · Gyr')+'</span></div>';
    durations.forEach(([name,detail,points],j)=>{
      const [lo,hi]=points[u][r];
      h+='<div class="row '+(j===0?'focus':'')+'"><span><b>'+name+'</b><small>'+detail+'</small></span><div class="track">'+ticks+'<div class="bar" style="left:'+pos(lo)+';right:calc(100% - '+pos(hi)+')"></div>';
      h+='<i class="ring" style="left:'+pos(clocks[0][r])+'"></i><i class="square" style="left:'+pos(clocks[1][r])+'"></i></div><span class="num">'+fixed(lo)+'–'+fixed(hi)+'</span></div>';
    });
    $('plot').innerHTML=h;
    $('note').textContent='The intervals overlap in data and use a log slope of H between 0 and 2. '+(u?'The outer envelopes allow unknown correlations.':'The split forest uses mock correlations and other unreported BAO correlations are set to zero.')+' These are indirect time estimates, conditional on effective redshifts and measurement transfer.';
    return;
  }
  if(windows) {
    const e=$('err').selectedIndex;
    $('head').textContent='What if the two measurements average over redshift?';
    $('sub').textContent='Bounds on H(0.70) / H(1.50) from the narrow DESI pair, allowing a log slope of 0 to 2 in each bin.';
    const pos=x=>((x-.53)/.29*100)+'%';
    let ticks='',axis='';
    for(const x of [.55,.61,.67,.73,.79]){
      ticks+='<span class="tick" style="left:'+pos(x)+'"></span>';
      axis+='<span class="mark" style="left:'+pos(x)+'">'+fixed(x,2)+'</span>';
    }
    let h='<div class="legend"><span>Point ratios from the earlier offset fits</span><span><i class="ring"></i>ΛCDM</span><span><i class="square"></i>Quintic</span></div>';
    h+='<div class="row read"><span>Assumption</span><div class="track">'+axis+'</div><span class="num">Range</span></div>';
    const [a,b]=samples[0][4][0][1];
    for(const [title,note,vals] of limits){
      const [lo,hi]=vals[e];
      h+='<div class="row '+(title==="Fixed weights"?'focus':'')+'"><span><b>'+title+'</b><small>'+note+'</small></span><div class="track">'+ticks+'<div class="bar" style="left:'+pos(lo)+';right:calc(100% - '+pos(hi)+')"></div>';
      h+='<i class="ring" title="ΛCDM '+fixed(a,4)+'" style="left:'+pos(a)+'"></i><i class="square" title="Quintic '+fixed(b,4)+'" style="left:'+pos(b)+'"></i></div><span class="num"><b>'+fixed(lo)+' – '+fixed(hi)+'</b></span></div>';
    }
    $('plot').innerHTML=h;
    $('note').innerHTML='The bins cover 0.6–0.8 and 1.4–1.6. We model averages of radial dilations. Fixed weights use a density proxy. Bend limits the change of log slope per unit ln(1+z). Symbols mark reference ratios only. '+(e?'These envelopes include Gaussian measurement errors.':'Exact averages are hypothetical. The actual response remains uncertain.');
    return;
  }
  if(costs){
    $('head').textContent="How far must each fit move?";
    $('sub').textContent="Fit clocks and supernovae. Require one curve and one ruler to meet the selected limits.";
    let h='<div class="row fit hdr"><span>Equation</span><span></span><strong>Refit cost</strong><strong>Initial Δχ²</strong><strong>Final ΔQ</strong></div>';
    for(const [name,vals] of families){
      const [loss,raw,q]=vals[c][$('stage').selectedIndex];
      h+='<div class="row fit"><b>'+name+'</b><div><div class="fill" style="width:'+(loss/5.2*100)+'%"></div></div><strong>'+fixed(loss,2)+'</strong><strong>'+diff(raw)+'</strong><strong>'+diff(q)+'</strong></div>';
    }
    $('plot').innerHTML=h;
    $('note').innerHTML="Bars give the increase in training χ² for a feasible refit. Initial Δχ² and final penalized score ΔQ are relative to ΛCDM under the same calibration. Lower is better. The overlapping checks impose separate limits and never contribute a summed score.";
    return;
  }
  $('head').textContent=t?"A bound on H(0.70) / H(1.50)":"Can existing measurements separate the curves?";
  $('sub').textContent=t?"Allow the logarithmic slope of H to range from 0 to 2 across the two short gaps.":"Each row measures H at the lower redshift divided by H at the higher one.";
  let h='<div class="legend"><span><i class="dot"></i>'+(t?'95% envelope':'Estimate and 95% interval')+'</span><span><i class="ring"></i>ΛCDM</span><span><i class="square"></i>Quintic</span></div>';
  let ticks="",axis="";
  for(const x of [.56,.61,.66,.71,.76]){
    ticks+='<span class="tick" style="left:'+pct(x)+'"></span>';
    axis+='<span class="mark" style="left:'+pct(x)+'">'+fixed(x,2)+'</span>';
  }
  h+='<div class="row read"><span>Survey · z pair</span><div class="track">'+axis+'</div><span class="num">Ratio</span></div>';
  samples.forEach(([name,z,v,bounds,predictions],i)=>{
    const [lo,hi]=bounds[t], [a,b]=predictions[c][t];
    h+='<div class="row '+(i?'':'focus')+'"><span><b>'+name+'</b><small>'+z+'</small></span><div class="track">'+ticks+'<div class="bar" style="left:'+pct(lo)+';right:calc(100% - '+pct(hi)+')"></div>';
    if(!t)h+='<i class="dot" style="left:'+pct(v)+'"></i>';
    h+='<i class="ring" title="ΛCDM '+fixed(a,4)+'" style="left:'+pct(a)+'"></i><i class="square" title="Quintic '+fixed(b,4)+'" style="left:'+pct(b)+'"></i></div><span class="num"><b>'+(t?'':fixed(v))+'</b><small>'+fixed(lo)+' – '+fixed(hi)+'</small></span></div>';
  });
  const [a,b]=samples[0][4][c][t];
  $('plot').innerHTML=h;
  $('note').innerHTML='<b>First row</b> · The earlier fits predict '+fixed(a,4)+' for ΛCDM and '+fixed(b,4)+' for the quintic. '+(t?'The slope condition gives a range, with no unique centre. ':'')+'The fits already used DESI DR2. These overlapping reductions share tracers. Each assumes a common uncalibrated ruler and zero cross-bin covariance. ShapeFit uses profile limits.';
}
$('depend').onchange=$('precision').onchange=$('mock').onchange=$('stage').onchange=$('span').onchange=$('uncert').onchange=$('z').onchange=$('cal').onchange=$('err').onchange=show;
for(const id of ['rates','ages','bins','refit','coverage','future']){
  $(id).onclick=()=>{costs=id==='refit';windows=id==='bins';ages=id==='ages';coverage=id==='coverage';future=id==='future';show()};
}
show();
</script></body></html>
"""
if __name__ == "__main__":
    out = Path(sys.argv[1])
    (out / "comparison.html").write_text(chart(out))
