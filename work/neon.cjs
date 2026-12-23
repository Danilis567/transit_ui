const {chromium}=require('playwright-core')
;(async()=>{const b=await chromium.launch({channel:'msedge'});try{let p=await b.newPage({viewport:{width:1440,height:900}});p.on('pageerror',e=>console.log(e.message.slice(0,220)));p.on('response',r=>{if(r.status()>=400)console.log(r.status(),r.url().slice(0,130))})
for(let path of ['/projects/gokdere','/projects','/']){
const res=await p.goto('http://127.0.0.1:3000'+path,{timeout:100000,waitUntil:'domcontentloaded'});console.log(res.status(),path,await p.title(),await p.locator('a[href="/projects/gokdere"]').count())
if(path.endsWith('gokdere')){console.log((await p.locator('body').innerText()).slice(0,700));await p.evaluate(()=>document.querySelectorAll('img').forEach(i=>i.loading='eager'));await p.waitForLoadState('networkidle',{timeout:18000}).catch(()=>{});console.log(await p.evaluate(()=>[...document.images].filter(i=>i.src.includes('gokdere')).map(i=>[i.naturalWidth,i.width,i.height])));await p.screenshot({path:'neon.jpg',fullPage:true})}
}}finally{await b.close()}})()
