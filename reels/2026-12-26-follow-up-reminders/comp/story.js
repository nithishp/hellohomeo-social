const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async()=>{const b=await chromium.launch({args:['--no-sandbox','--font-render-hinting=none']});const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('http://localhost:8765/story.html');await p.evaluate(()=>window.ready);await p.waitForTimeout(300);await p.screenshot({path:'../out/story.png'});await b.close();})();
