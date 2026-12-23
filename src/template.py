"""Browser presentation resource."""

CONTENT = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover">
<meta name="theme-color" content="#fffbed"><meta name="apple-mobile-web-app-capable" content="yes"><title>Mini Mini Golf 3D — Snack World</title>
<style>
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent;user-select:none;-webkit-user-select:none}
html,body{margin:0;height:100%;background:#10331f;color:#2b1d0e;font-family:-apple-system,"Apple SD Gothic Neo","Noto Sans KR",sans-serif,sans-serif;overflow:hidden;touch-action:none}
#app{position:fixed;inset:0;display:flex;flex-direction:column;padding:env(safe-area-inset-top) env(safe-area-inset-right) env(safe-area-inset-bottom) env(safe-area-inset-left)}
#hud{display:flex;justify-content:space-around;background:linear-gradient(#456a8c,#2f4d6b);border-bottom:4px solid #1d3248;padding:6px 4px;color:#fff}
#hud div{text-align:center;line-height:1.1}#hud small{display:block;font-size:10px;letter-spacing:1px;color:#b9d0e6}#hud b{font-size:20px}
#stage{flex:1;min-height:0;position:relative;touch-action:none;background:#e4e6ea}
#cv{display:block;width:100%;height:100%}
#banner{position:absolute;left:0;right:0;top:34%;text-align:center;font-weight:900;font-size:30px;color:#fff;background:rgba(20,35,52,.62);padding:12px 0;opacity:0;transition:opacity .4s;pointer-events:none}
#banner em{display:block;font-style:normal;font-size:18px;color:#ffe08a;margin-top:2px}
#banner small{display:block;font-size:13px;font-weight:600;margin-top:4px;color:#d6e6f5}
#toast{position:absolute;left:0;right:0;top:12px;text-align:center;font-weight:800;font-size:17px;color:#fff;background:rgba(0,0,0,.6);padding:8px 0;opacity:0;transition:opacity .3s;pointer-events:none}
#zoom{position:absolute;right:10px;top:50%;transform:translateY(-50%);display:flex;flex-direction:column;gap:8px}
#lside{position:absolute;left:10px;top:50%;transform:translateY(-50%);display:flex;flex-direction:column;gap:8px}
#lside button{width:44px;height:44px;border-radius:50%;border:2px solid #1d3248;background:rgba(255,255,255,.92);font-size:22px}
#settings{position:fixed;inset:0;background:rgba(14,26,40,.7);display:none;align-items:center;justify-content:center;padding:16px;z-index:20;touch-action:pan-y}
.sl{display:block;text-align:left;font-weight:700;margin:14px 4px}.sl b{float:right;color:#e8532b}.sl input{display:block;width:100%;margin-top:8px;accent-color:#2f8f4e;height:28px}
.big:disabled{background:#b9b2a3;box-shadow:none}.big.alt{background:#5b6b7d;box-shadow:0 4px 0 #3c4855}.big.alt2{background:#e8532b;box-shadow:0 4px 0 #a83a1d}.big.danger{background:#d23b3b;box-shadow:0 4px 0 #8f2424}
.yn{display:flex;gap:10px}.yn .big{flex:1}
#zoom button.free{background:#ffe08a;border-color:#e8532b}
#zoom button{width:40px;height:40px;border-radius:50%;border:2px solid #1d3248;background:rgba(255,255,255,.9);font-size:22px;font-weight:800;color:#1d3248}
#hint{position:absolute;left:10px;bottom:8px;font-size:11px;color:#30465b;background:rgba(255,255,255,.7);border-radius:8px;padding:3px 8px;pointer-events:none}
#bar{display:flex;align-items:center;gap:8px;justify-content:space-between;background:linear-gradient(#456a8c,#2f4d6b);border-top:4px solid #1d3248;padding:6px 10px;min-height:44px}
#bar button{border:0;background:#e8532b;color:#fff;border-radius:10px;padding:8px 12px;font-weight:700;font-size:14px}
#bMull{display:none}#perks{font-size:22px;letter-spacing:4px}
#ov{position:fixed;inset:0;background:rgba(14,26,40,.86);display:none;align-items:center;justify-content:center;padding:16px;overflow:auto;touch-action:pan-y}
.card{background:#fff3d6;border:4px solid #c98e50;border-radius:18px;padding:18px;width:100%;max-width:380px;text-align:center;box-shadow:0 8px 30px rgba(0,0,0,.5)}
.logo{font-weight:900;font-size:52px;line-height:.9;color:#e8532b;text-shadow:3px 3px 0 #2b1d0e;letter-spacing:2px}.logo span{color:#2f8f4e;font-size:40px}
h2{margin:4px 0 8px}.tag{margin:10px 0;line-height:1.5}.sub{font-size:12px;color:#8a6a3a;margin:8px 0 4px;line-height:1.5}
.row{margin:10px 0}.big{width:100%;border:0;background:#2f8f4e;color:#fff;font-size:20px;font-weight:800;padding:14px;border-radius:14px;margin-top:12px;box-shadow:0 4px 0 #1d6234}
.big:active{transform:translateY(3px);box-shadow:0 1px 0 #1d6234}.big2{font-size:34px;font-weight:900;color:#e8532b;margin:4px 0}
.mini{border:0;background:#e8532b;border-radius:8px;padding:4px 8px;font-size:16px}.link{border:0;background:none;color:#8a6a3a;text-decoration:underline;margin-top:10px;font-size:12px}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:4px}.stats div{background:#fff;border-radius:8px;padding:6px 2px}.stats b{display:block;font-size:15px}.stats small{font-size:9px;color:#8a6a3a}
.zone{display:inline-block;background:#2f4d6b;color:#fff;font-weight:800;border-radius:20px;padding:4px 12px;font-size:13px;margin-bottom:4px}.hname{font-weight:800;color:#e8532b;font-size:18px;margin:-4px 0 6px}.newg{background:#fff;border:2px dashed #e8532b;border-radius:10px;padding:6px 8px;font-size:12px;text-align:left;margin:4px 0}.newg b{background:#e8532b;color:#fff;border-radius:6px;padding:1px 5px;margin-right:4px}
.pbar{height:14px;background:#ead8b6;border-radius:8px;overflow:hidden;margin:8px 0 2px}.pbar i{display:block;height:100%;width:0;background:linear-gradient(90deg,#2f8f4e,#7bd389);transition:width .2s}
.mini18{display:grid;grid-template-columns:repeat(6,1fr);gap:4px;margin:8px 0}.mini18 div{background:#fff;border-radius:6px;padding:2px;opacity:.35;border:2px solid transparent}.mini18 div.cur{opacity:1;border-color:#e8532b}.mini18 div.done{opacity:1}.mini18 canvas{width:100%;display:block;border-radius:4px}.mini18 small{font-size:9px;color:#8a6a3a}
.clist{max-height:46vh;overflow:auto;text-align:left;font-size:13px;margin:8px 0}.clist div{display:flex;gap:8px;padding:4px 6px;border-bottom:1px solid #ecdcbc}.clist b{width:20px;color:#8a6a3a}.clist span{flex:1}.clist em{font-style:normal;font-weight:700}.clist .zh{background:#2f4d6b;color:#fff;font-weight:800;border-radius:6px;margin-top:6px}
.log{font-size:12px;text-align:left;min-height:64px;margin:6px 0;color:#5a4220}#th{border-radius:8px;border:3px solid #c98e50}
.perk{display:flex;gap:12px;align-items:center;width:100%;text-align:left;border:3px solid #c98e50;background:#fff;border-radius:12px;padding:10px;margin-top:8px}
.perk span{font-size:32px}.perk b{display:block}.perk small{color:#6a5030;font-size:12px}
.grid{display:grid;grid-template-columns:repeat(6,1fr);gap:4px;margin:10px 0}.sc{background:#fff;border-radius:6px;padding:3px 0;line-height:1.1}.sc b{display:block;font-size:17px}.sc small{font-size:9px;color:#8a6a3a}
.d-1{background:#c9f0cf}.d-2{background:#8fdc9b}.d1{background:#ffe0c8}.d2{background:#ffb99a}
/*STYLE*/</style></head><body>
<div id="app">
<div id="hud"><button id="bSet" aria-label="Settings"></button><div><small>HOLE</small><b id="hHole">-</b></div><div><small>PAR</small><b id="hPar">-</b></div><div><small>STROKES</small><b id="hStr">0</b></div><div><small>TOTAL</small><b id="hTot">E</b></div><button id="scores" aria-label="Scorecard"></button></div>
<div id="stage"><canvas id="cv"></canvas><div id="banner"></div><div id="toast"></div>
<div id="course"></div><div id="zoom"><button id="fit" aria-label="Fit course">⛶</button><button id="camBtn" aria-label="Toggle camera lock">🔒</button><button id="zIn" aria-label="Zoom in">＋</button><button id="zOut" aria-label="Zoom out">－</button></div><div id="hint">Drag to shoot · Pinch to zoom · 🔒 Pan</div></div>
<div id="bar"><button id="bMull">⏪ Mulligan <span id="mCnt"></span></button><span id="perks"></span><b id="power">POWER</b><div id="meter"><i id="fill"></i></div><b id="pct">0%</b><button id="bSnd" aria-label="Toggle sound">🔊</button></div>
</div>
<div id="ov"></div>
<div id="settings"></div>
<script>/*THREE*/
</script>
<script>
const GD=/*PRIOR*/;
/*ENGINE*/
/*RENDER*/
/*UI*/
/*SYSTEM*/
/*MOBILE*/
</script></body></html>
"""
