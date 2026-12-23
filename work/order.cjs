const {chromium}=require('playwright-core')
;(async()=>{let b=await chromium.launch({channel:'msedge'}),p=await b.newPage({viewport:{width:1530,height:900}})
for(let path of ['/','/projects','/projects/gokdere']){
await p.goto('http://127.0.0.1:3000'+path,{waitUntil:'networkidle'})
console.log(path,await p.evaluate(()=>[...document.querySelectorAll('a[href^="/projects/"]')].map(x=>x.pathname.split('/').pop())),await p.evaluate(()=>[...document.images].filter(x=>x.src.includes('gokdere-kapak')).map(x=>x.naturalWidth)))
if(path==='/')console.log('KRON',await p.locator('a[href="/projects/kron"]').first().evaluate(x=>{let r=x.getBoundingClientRect();return r.x+r.width/2}))
}await b.close()})()
