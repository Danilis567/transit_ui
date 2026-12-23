const {chromium}=require('playwright-core'),url=require('url')
;(async()=>{const b=await chromium.launch({channel:'msedge'});const p=await b.newPage({viewport:{width:1920,height:3400}});await p.goto(url.pathToFileURL(process.cwd()+'/logo/index.html').href);await p.evaluate(()=>document.fonts.ready)
for(let i=0;i<6;i++){let y=await p.evaluate(i=>{window.scrollTo(0,i*3400);return window.scrollY},i);console.log(y);await p.screenshot({path:'work/part'+y+'.png'})}await b.close()})()
