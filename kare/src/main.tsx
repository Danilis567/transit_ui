import {useState,useEffect,useRef,useLayoutEffect} from 'react'
import {createRoot} from 'react-dom/client'
import Screen from './Screen'
import {cases} from './data'
import './gallery.css'

type Point={x:number,y:number}
type Note=Point & {id:string,text:string}
const nameOf=(id:string)=>cases.find(c=>c.id===id)?.title||id
const key='gokdere-kare-revizyon-1'
const number=(n:number)=>String(n).padStart(2,'0')
function read():Note[]{try{return JSON.parse(localStorage.getItem(key)||'[]')}catch{return []}}
function Preview({id}:{id:string}){
 const box=useRef<HTMLDivElement>(null)
 const [k,set]=useState(0)
 useLayoutEffect(()=>{const el=box.current!,r=new ResizeObserver(()=>set(el.clientWidth/1080));r.observe(el);return ()=>r.disconnect()},[])
 return <div ref={box} className="preview"><div style={{transform:'scale('+k+')',transformOrigin:'0 0'}}><Screen id={id}/></div></div>
}
function App(){
 const [id,open]=useState(''),[notes,save]=useState(read),[review,mode]=useState(false),[draft,edit]=useState<Point|null>(null),[warning,warn]=useState(false)
 const [view,set]=useState({x:0,y:0,k:1}), area=useRef<HTMLDivElement>(null)
 const drag=useRef<{a:number,b:number,x:number,y:number}|null>(null)
 function fit(){const el=area.current;if(!el)return;const k=Math.min((el.clientWidth-48)/1080,(el.clientHeight-32)/1080);set({k,x:(el.clientWidth-1080*k)/2,y:(el.clientHeight-1080*k)/2})}
 function zoom(f:number,a=area.current!.clientWidth/2,b=area.current!.clientHeight/2){set(v=>{const k=Math.max(.08,Math.min(5,v.k*f));return {k,x:a-(a-v.x)*k/v.k,y:b-(b-v.y)*k/v.k}})}
 useLayoutEffect(()=>{if(!id)return;fit();const r=new ResizeObserver(fit);r.observe(area.current!);return ()=>r.disconnect()},[id,review])
 useEffect(()=>{try{localStorage.setItem(key,JSON.stringify(notes))}catch{warn(true)}},[notes])
 function close(){open('');mode(false);edit(null)}
 useEffect(()=>{if(!id)return;const fn=(e:KeyboardEvent)=>{if(e.key==='Escape'){if(draft)edit(null);else close()}};document.body.style.overflow='hidden';window.addEventListener('keydown',fn);return ()=>{document.body.style.overflow='';window.removeEventListener('keydown',fn)}},[id,draft])
 function download(){
 const t='# Gökdere Ulaşım · Kare ekran revizyonları\n\n1080 × 1080 px · Başlangıç sol üst köşe\n\n'+notes.map((n,i)=>'## '+(i+1)+'. '+nameOf(n.id)+' · x='+n.x+', y='+n.y+' px\n\n'+n.text+'\n').join('\n')
 const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([t],{type:'text/markdown;charset=utf-8'}));a.download='revizyonlar.md';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),5000)
 }
 const exportBtn=<button className="blue" onClick={download} disabled={!notes.length}>revizyonlar.md indir ↓</button>
 return <>
 <header className="mast"><a className="word" href="#"><img src="./assets/gokdere-beyaz.svg" alt=""/>Gökdere Ulaşım</a><nav><a href="../index.html">Şerit ekranlar</a><a href="#arac">Araç içi</a><a href="./brand.html" target="_blank" rel="noreferrer">Marka kılavuzu ↗</a><button onClick={()=>{open(notes[0]?.id||cases[0].id);mode(true)}}>Revizyonlar ({notes.length})</button></nav></header>
 <main className="gallery"><div className="intro"><h1>Kare ekranlar</h1><span>Tavan göstergesi　/　1080 × 1080 px</span></div>
 <div className="squares">{cases.map(({id:c,title},i)=><section className="sample" key={c}><div className="line"><h2><b>{number(i+1)}</b>{title}</h2><a href={'./png/'+c+'.png'} download>PNG indir ↓</a></div><button className="frame" aria-label={title+' ekranını büyüt'} onClick={()=>open(c)}><Preview id={c}/></button></section>)}
 </div><section id="arac"><h2>Araç içinde</h2><div>{['seyir','sol'].map(c=><a key={c} href={'./arac/'+c+'.png'} target="_blank" rel="noreferrer"><img loading="lazy" src={'./arac/'+c+'.png'} alt={'Tavan · '+nameOf(c)}/>{nameOf(c)} ↗</a>)}</div></section>
 </main>
 {id&&<div className="viewer" role="dialog" aria-modal="true" aria-label={nameOf(id)}>
 <div className="tools"><button onClick={close}>← Galeri</button><strong>{nameOf(id)}</strong><div><button aria-label="Uzaklaştır" onClick={()=>zoom(.8)}>−</button><button title="Gerçek boyut" onClick={()=>zoom(1/view.k)}>%{Math.round(view.k*100)}</button><button aria-label="Yakınlaştır" onClick={()=>zoom(1.25)}>+</button><button onClick={fit}>Sığdır</button></div><button aria-pressed={review} onClick={()=>{mode(!review);edit(null)}}>Revizyon modu</button></div>
 <div className="space"><div className={'area '+(review?'aim':'')} ref={area} onWheel={e=>{const r=e.currentTarget.getBoundingClientRect();zoom(Math.exp(-e.deltaY*.0015),e.clientX-r.left,e.clientY-r.top)}}
 onPointerDown={e=>{if(e.button!==0)return;e.currentTarget.setPointerCapture(e.pointerId);drag.current={a:e.clientX,b:e.clientY,x:view.x,y:view.y}}}
 onPointerMove={e=>{let d=drag.current;if(d)set({...view,x:d.x+e.clientX-d.a,y:d.y+e.clientY-d.b})}}
 onPointerCancel={()=>drag.current=null}
 onPointerUp={e=>{let d=drag.current;drag.current=null;if(!d||!review||Math.hypot(e.clientX-d.a,e.clientY-d.b)>4)return;const r=e.currentTarget.getBoundingClientRect(),x=Math.floor((e.clientX-r.left-view.x)/view.k),y=Math.floor((e.clientY-r.top-view.y)/view.k);if(x>=0&&y>=0&&x<1080&&y<1080)edit({x,y})}}>
 <div className="plane" style={{transform:'translate('+view.x+'px,'+view.y+'px) scale('+view.k+')'}}><Screen id={id}/></div>
 {review&&[...notes,...(draft?[{...draft,id,text:''}]:[])].map((n,i)=>n.id===id&&<span className="pin" key={i} style={{left:view.x+n.x*view.k,top:view.y+n.y*view.k}}>{i+1}</span>)}
 </div>
 {review&&<aside className="notes"><h2>Revizyonlar ({notes.length})</h2><p>Ekranda bir noktaya tıklayıp not ekleyin.</p>
 {draft&&<form key={draft.x+'-'+draft.y} onSubmit={e=>{e.preventDefault();const text=String(new FormData(e.currentTarget).get('note')).trim();if(text){save([...notes,{...draft,id,text}]);edit(null)}}}><b>{nameOf(id)} · {draft.x}, {draft.y} px</b><textarea autoFocus required name="note" placeholder="Revizyon notu"/><button className="blue">Kaydet</button><button type="button" onClick={()=>edit(null)}>Vazgeç</button></form>}
 {exportBtn}{warning&&<p>Kalıcı kayıt kullanılamıyor. Notları indirin.</p>}
 {notes.map((n,i)=><article key={i}><b>{i+1}. {nameOf(n.id)}</b><small>x {n.x}　y {n.y} px</small><p>{n.text}</p><button onClick={()=>save(notes.filter((_,j)=>j!==i))}>Sil</button></article>)}</aside>}
 </div><div className="hint">Tekerlekle yakınlaştırın · Sürükleyerek kaydırın · Esc ile çıkın</div></div>}
 </>
}
const raw=new URLSearchParams(location.search).get('ekran')
createRoot(document.getElementById('root')!).render(raw&&cases.some(c=>c.id===raw)?<Screen id={raw}/>:<App/>)


