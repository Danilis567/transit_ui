const {chromium}=require('playwright-core')
;(async()=>{
const b=await chromium.launch({channel:'msedge'}),p=await b.newPage({viewport:{width:1920,height:360},reducedMotion:'reduce'})
for(const id of 'seyir sol sag terminal ariza iptal anons'.split(' ')){
await p.goto('http://127.0.0.1:5317/?ekran='+id)
await p.waitForSelector('.screen')
await p.evaluate(()=>document.fonts.ready)
console.log(id,await p.evaluate(()=>{
const els=[...document.querySelectorAll('.screen *')],r=els.map(e=>e.getBoundingClientRect())
return [document.body.scrollWidth,document.body.scrollHeight,[...new Set(els.map(e=>getComputedStyle(e).fontSize))],els.filter((e,i)=>e.clientWidth&&e.scrollWidth>e.clientWidth+1||r[i].x<24||r[i].y<24||r[i].bottom>336||r[i].right>1896).map(e=>[e.className,e.getBoundingClientRect().bottom]),[...document.images].every(i=>i.naturalWidth)]
}))
await p.screenshot({path:'png/'+id+'.png'})
}
await b.close()})()
