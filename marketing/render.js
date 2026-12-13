// node render.js day01 <outdir> [fps] [onlyTimes...]
const {chromium}=require('playwright');const path=require('path');
(async()=>{const [day,dir,fpsA,...only]=process.argv.slice(2);const fps=+fpsA||30;
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.resolve(__dirname,'html',day+'.html'));await p.evaluate(()=>document.fonts.ready);
await p.evaluate(()=>Promise.all([...document.images].map(i=>i.complete?1:new Promise(r=>i.onload=i.onerror=r))));
const dur=await p.evaluate(()=>VIDEO.duration);
const times=only.length?only.map(Number):[...Array(Math.round(dur*fps)).keys()].map(i=>i/fps);
let i=0;for(const t of times){await p.evaluate(ms=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=ms}),t*1000);
await p.screenshot({path:`${dir}/f${String(i++).padStart(4,'0')}.png`,type:'png'});}
await b.close()})();
