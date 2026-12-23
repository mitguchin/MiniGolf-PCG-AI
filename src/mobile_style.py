"""Browser presentation resource."""

CONTENT = r"""@font-face{font-family:Fred;src:url(data:font/woff2;base64,@@FONT@@);font-weight:700 1000}
:root{--ink:#103f41;--base:#fffbed;--sun:#ffcf43;--mint:#087968}
body{color:var(--ink);background:#a9e3db;font-family:Arial,'Apple SD Gothic Neo','Noto Sans CJK KR',sans-serif}
button{font-family:inherit;cursor:pointer;color:inherit;touch-action:manipulation}
#app{background:var(--base)}
#stage{overflow:hidden}
#hud,#bar{width:100%;background:var(--base);color:var(--ink);border:0;display:flex;align-items:center;gap:4px;justify-content:center;padding:8px}
#hud{box-shadow:0 3px 12px #522b2b22;z-index:1}
#hud div{flex:1;max-width:100px}
#hud small,#power,#pct,.eyebrow{font:700 12px Fred,sans-serif;letter-spacing:1px;color:#387772}
#hud b{font:700 23px Fred,sans-serif;line-height:1.05}
#hud div:nth-child(4) b{color:#e65531}
#hud button,#bar button,#zoom button,.round{flex:none;border:0;border-radius:16px;width:44px;height:44px;background:#e0f1e5;display:grid;place-items:center;font:bold 23px Arial;color:var(--ink);padding:0}
#zoom{top:auto;bottom:12px;right:12px;transform:none;gap:7px}
#zoom button,.round{background:var(--base);box-shadow:0 3px 0 #27534f55,0 3px 10px #18414026}
#zoom .free{background:var(--sun)}
#course,#hint{position:absolute;left:50%;transform:translateX(-50%);color:white;background:#103f41e8;text-align:center;border-radius:24px;font-size:13px;font-weight:700;padding:8px 14px;pointer-events:none;white-space:nowrap}
#course{top:12px;max-width:94%;overflow:hidden;text-overflow:ellipsis}
#hint{bottom:13px;max-width:calc(100% - 86px);white-space:normal;width:max-content;word-break:keep-all}
#toast{top:55px;z-index:2;font-size:14px;background:#103f41e8}
#bar{gap:10px;padding:10px 14px}
#bar #bMull{display:none;width:auto;font-size:13px;padding:5px}
#perks:empty,#banner{display:none}
#perks{position:absolute;left:10px;bottom:calc(115px + env(safe-area-inset-bottom));display:flex;writing-mode:vertical-lr;font-size:18px;pointer-events:none}
#meter{flex:1;max-width:430px;height:18px;overflow:hidden;background:#d2e7dc;border-radius:16px;position:relative}
#meter:after{content:"";position:absolute;inset:0;background:repeating-linear-gradient(90deg,transparent 0 calc(10% - 2px),#fff9 calc(10% - 2px) 10%)}
#fill{display:block;height:100%;background:linear-gradient(90deg,#32bc88,#ffd648,#ff5f43);width:0}
#pct{width:42px;text-align:right;font-size:16px;color:var(--ink)}
#ov,#settings{background:#0a3d40ad;z-index:5;touch-action:pan-y}
#settings{z-index:10}
.card{max-height:100%;overflow:auto;overscroll-behavior:contain;border:0;background:var(--base);padding:22px;border-radius:26px;box-shadow:0 6px 0 #e9d9b8,0 12px 38px #123a4055;word-break:keep-all}
.big{background:var(--sun);color:var(--ink);box-shadow:0 5px 0 #df8e21;border-radius:19px}
.big.alt,.zone,.clist .zh{background:var(--mint);color:white}
.big.alt{box-shadow:0 4px 0 var(--ink)}
.big.danger{color:white}
.sub,.log,.link,.stats small,.sc small{color:#53706d}
.link{padding:10px;font-size:14px}
.sc.active{background:var(--sun)}
.newg,.perk{border:1px solid #c3dfcd;padding:10px;line-height:1.6}
#th{max-height:32vh;width:auto;border:0}
.home #hud,.home #bar,.home #stage>div{display:none}
.home #ov{background:linear-gradient(#84dedec9,transparent 30%,transparent 68%,#419a9b88);padding:0}
#welcome{height:100%;width:100%;position:relative;overflow:hidden}
#options{position:absolute;top:calc(16px + env(safe-area-inset-top));right:16px;z-index:3}
.brand{position:absolute;top:calc(5% + env(safe-area-inset-top));left:50%;transform:translateX(-50%) rotate(-6deg);text-align:center;font:700 min(13vw,6.8vh,68px)/.87 Fred,sans-serif;white-space:nowrap;letter-spacing:-.035em;color:var(--base);-webkit-text-stroke:.16em var(--ink);paint-order:stroke fill;text-shadow:0 .11em var(--ink)}
.brand strong{font-size:1.58em;color:var(--sun);display:block;letter-spacing:-.045em}
.brand i{position:absolute;left:-15%;top:38%;color:#fff;font-size:.58em;text-shadow:none}
.brand i+i{left:104%;top:12%;color:var(--sun);font-size:.8em}
.brand span{font:900 .3em Arial,sans-serif;color:#fff;display:block;background:#f65f3e;-webkit-text-stroke:0;text-shadow:none;letter-spacing:.16em;width:max-content;margin:.45em auto 0;border-radius:30px;padding:.42em 1.35em;border:3px solid var(--ink);box-shadow:0 3px var(--ink)}
.start{position:absolute;bottom:calc(3.5% + env(safe-area-inset-bottom));left:50%;transform:translateX(-50%);width:min(74%,300px);text-align:center}
.eyebrow{color:white;font-size:14px;background:var(--ink);width:max-content;padding:6px 18px;border-radius:18px;margin:auto}
#go{border:3px solid var(--ink);box-shadow:inset 0 4px #ffe892,0 4px #e98c24,0 8px var(--ink);border-radius:50px;font-size:22px;padding:14px;margin:8px 0 18px;font-weight:900}
#go span{font-size:17px;margin-right:6px}
#custom{background:var(--base);font-size:14px;font-weight:800;border:0;border-radius:24px;padding:12px 21px;box-shadow:0 3px #26575855}
button:active{transform:translateY(2px)}
@media(max-height:540px){.brand{left:19%;top:22%;font-size:min(7vw,10vh)}.start{left:80%;width:32%;bottom:9%}#go{font-size:17px;padding:10px}#custom{font-size:12px}#hud,#bar{padding:3px}#hud button,#bar button{height:38px}#zoom{flex-direction:row;top:6px;bottom:auto}#course{left:6px;transform:none;max-width:42%}#hint{bottom:3px;padding:4px 9px;font-size:11px}}
/* Enamel scoreboard and printed snack labels */
:root{--ink:#152d54;--sun:#ffca34;--mint:#164a75;--base:#fff4d9}
#app,#hud,#bar{background:#132647}
#hud,#bar{color:white;background:linear-gradient(#345784,#1d3962 54%,#11294e);border-block:3px solid #d4a549;box-shadow:0 3px 12px #24121644}
#hud small,#power,#pct{color:#ffdb73}
#hud b{color:#fff9e2;text-shadow:0 2px #081129}
#hud div:nth-child(4) b{color:#ffdb73}
#hud div+div{border-left:1px solid #91b8cc55}
#hud button,#bar button,#zoom button,.round{color:#fff6d7;background:linear-gradient(#3d6395,#122c52);border:2px solid #ffdb81;border-radius:50%;box-shadow:0 3px 0 #0d1d37,0 4px 10px #180f2b4a}
#zoom .free{background:#bb2724}
#course,#hint,#toast{background:#122949ed;color:#fffae4}
#course{border:2px solid #ffe3a6;box-shadow:0 3px 5px #31111433}
#meter{border:2px solid #0f1c36;background:#091b37;height:22px}
#meter:after{opacity:.45}
#fill{background:linear-gradient(#fff5a4,transparent 35%),linear-gradient(90deg,#50de84,#ffc438,#f54831)}
.home #ov{background:linear-gradient(#42181555,transparent 26%,transparent 67%,#3313239e)}
.brand{transform:translateX(-50%) rotate(-7deg) skew(-5deg);top:calc(5.7% + env(safe-area-inset-top));filter:drop-shadow(0 5px 0 #621916) drop-shadow(0 7px 8px #230a1155);color:#fff5ae}
.brand:before{position:absolute;inset:4% -13% 0;z-index:-1;content:'';border:4px solid #ffe895;outline:3px solid #782824;border-radius:50%;background:repeating-conic-gradient(from 5deg,#203867 0deg 9deg,#294e81 9deg 18deg)}
.brand div{font-size:.95em;text-shadow:0 .09em #142957}
.brand strong{color:#ffcb39;-webkit-text-stroke:.103em #fff5c0;text-shadow:0 .08em #b42018,0 .105em #621116;font-size:1.46em;line-height:.98;letter-spacing:-.04em}
.brand i,.brand i+i{color:#ffe27d;-webkit-text-stroke:.1em #9f2f11}
.brand span{border:2px solid #ffdfa1;box-shadow:0 3px #771815;background:linear-gradient(#f84b2b,#a5111b);font-size:.29em}
.eyebrow,#custom{color:#fff2c8;background:#172d57;border:2px solid #ffcd64}
#go{background:linear-gradient(#ff6440,#ec3519 50%,#c1161d);color:#fff5d6;border:3px solid #fff2b0;box-shadow:inset 0 3px #ff9b68,0 4px #8a2017,0 7px #ffcc69,0 10px 14px #5a120967;text-shadow:0 2px #911618}
#custom{box-shadow:0 3px #0a1c37}
.card{background:linear-gradient(#fff9e8,#ffefca);border:3px solid #e6af54;box-shadow:0 0 0 5px #152d54,0 12px 35px #09163080}
#ov,#settings{background-color:#0d1e3cb0}
#ov:has(#welcome){background-color:transparent}
#ov .zone,.clist .zh{background:#1a3866}
@media(max-height:540px){.brand{top:24%}#hud,#bar{border-width:1px}}
@media(min-height:541px){#zoom.west{left:12px;right:auto}}
.start{width:min(95%,365px)}
#go{display:block;width:80%;margin:10px auto 19px}
#custom,#denPlay{font-size:13px;padding:11px 13px;font-weight:800;min-height:44px;vertical-align:middle}
#denPlay{color:#45200c;background:linear-gradient(#fff5b2,#ffbf42);border:2px solid #ffeca7;box-shadow:0 3px #803b1b;border-radius:24px}
@media(max-height:540px){.start{width:36%;bottom:4%}#custom,#denPlay{font-size:11px;padding:6px;min-height:36px;margin:3px auto}#go{margin:6px auto 12px}}
.card.picker{width:min(94vw,430px);padding:15px 12px;max-height:90dvh;touch-action:pan-y}
.picker h2{margin:6px 0 12px;font-size:23px}.tiles{display:grid;grid-template-columns:repeat(3,1fr);gap:7px}
.tiles button{background:linear-gradient(#27497a,#112b50);color:#fff6df;border:1px solid #f3bd5e;border-radius:12px;min-height:clamp(49px,8vh,70px);font:700 10px Fredoka,sans-serif;padding:3px 0}
.tiles button:nth-child(n+7){background:linear-gradient(#197571,#094643)}.tiles button:nth-child(n+13){background:linear-gradient(#934725,#592711)}
.tiles button:active{transform:scale(.95)}.tiles b{font:700 21px Fredoka,sans-serif;color:#ffda79;margin-right:4px}.tiles small{display:block;font:700 clamp(9px,2.75vw,12px) sans-serif;letter-spacing:-.5px}
.picker p{font-size:11px;margin:12px 0 0}.picker .link{margin:0;padding:9px}
.levels{font-size:12px;font-weight:800;color:#613416;margin:0 0 12px}
.reports details{padding:12px 8px;margin:8px 0;background:#fffbef;border:1px solid #d6ad69;border-radius:14px}
.reports summary{font-size:14px;font-weight:800;line-height:1.65;cursor:pointer}
.reports p{font-size:13px;line-height:1.55;margin:8px 0}
.reports h3{margin:16px 0 6px}
.card.signIn{width:min(90vw,380px);max-height:94dvh;box-sizing:border-box}
.signIn label{display:block;text-align:left;font-weight:700;font-size:14px;margin:12px 0}
.signIn input{display:block;box-sizing:border-box;width:100%;margin-top:5px;padding:12px;background:#fffcf4;border:2px solid #dea958;border-radius:12px;color:#152d54;user-select:text;-webkit-user-select:text;font-size:16px;touch-action:auto}
.signIn input:focus{outline:3px solid #29937e}
#loginError{font-size:14px;color:#a1251d}

.drawBox{width:min(94vw,440px);padding:20px 12px}
.drawRow{display:flex;justify-content:center;margin:32px auto}
.drawSlot{min-width:0;width:33.333%;max-width:132px;background:none;border:none;padding:0 3px;opacity:1}
.drawSlot:disabled{cursor:default}
.drawFace{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;min-height:clamp(112px,32vw,156px);border:3px solid #e8ac43;border-radius:16px;box-shadow:0 4px #af6839,inset 0 0 0 3px #fff9df;background:linear-gradient(#fffefa,#ffdf8d);color:#42284b;font-size:clamp(12px,3.4vw,16px);font-weight:800}
.drawFace span{font-size:clamp(34px,10vw,52px)}
.covered .drawFace{background:repeating-linear-gradient(45deg,#25467a 0 9px,#203863 9px 18px);color:#ffe393;font-size:42px}
.covered:enabled:hover .drawFace{border-color:#57d9b9}
.drawSlot:only-child{width:54%;max-width:190px}
.drawSlot:only-child .drawFace span{font-size:64px}
.picked .drawFace,.drawSlot:only-child .drawFace{box-shadow:0 4px #af6839,0 0 22px #ffbf32}
.drawBox #drawInfo{min-height:3em;line-height:1.5;margin:0 8px 12px}
#drawAction[hidden],#drawInfo[hidden]{display:none}
"""
