const {chromium}=require('playwright-core');
(async()=>{let b=await chromium.launch({channel:'msedge'});for(let width of [1360,390]){
let p=await b.newPage({viewport:{width,height:900}});await p.goto(process.argv[2]||'http://127.0.0.1:5317/logo');await p.evaluate(()=>document.fonts.ready)
console.log(p.url(),await p.evaluate(()=>[document.body.scrollWidth,document.body.scrollHeight,document.images.length,[...document.images].filter(i=>!i.naturalWidth).length,document.querySelectorAll('a,button,nav,script').length]))
await p.screenshot({path:'work/book'+width+'.jpg',fullPage:true})}await b.close()})()
