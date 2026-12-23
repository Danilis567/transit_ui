const {chromium}=require('playwright-core')
;(async()=>{const b=await chromium.launch({channel:'msedge'}),p=await b.newPage()
await p.goto('http://127.0.0.1:5317/?ekran=seyir')
console.log(await p.evaluate(async()=>{
await document.fonts.ready
let ctx=document.createElement('canvas').getContext('2d')
let digits=[...'0123456789'].map(n=>{let el=document.createElement('span');el.textContent=n;el.style.display='inline-block';document.querySelector('.clock').append(el);return el.getBoundingClientRect().width})
return [digits,[620,680].map((w,i)=>{ctx.font=w+' '+(i?132:132)+'px "Public Sans"';return [...'MHİĞğ'].map(c=>{let m=ctx.measureText(c);return [c,m.actualBoundingBoxAscent,m.actualBoundingBoxDescent]})})]
}).then(JSON.stringify))
await b.close()})()


