import {useLayoutEffect,useRef} from 'react'
import {route,stations,alerts} from './data'
import './tokens.css'
import './screens.css'

function badge(code:string){return <span key={code} className={'badge '+code}>{code}</span>}
function icon(name:string,alt=''){return <img src={'./assets/'+name+'.svg'} alt={alt}/>}
function Heading({label,name}:{label:string,name:string}){
 return <div className="heading"><div>{label}</div><div className="big">{name}</div></div>
}
function Travel(){
 return <>
  <div className="top">
    <div className="direction">{badge(route.line)}<div>Yön<div>{route.direction}</div></div></div>
    <Heading label="Sonraki durak" name={route.stops[route.active]}/>
    <div className="clock">{route.time}<div>{route.temperature}</div></div>
  </div>
  <div className="rail">{route.stops.map((name,i)=>
   <div key={name} className={i<route.active?'past':i===route.active?'current':''}><i/>{name}</div>)}</div>
 </>
}
function Station({id}:{id:keyof typeof stations}){
 const {name,transfers}=stations[id]
 const end=id==='terminal'
 return <>
 <div className="top">
 {badge(route.line)}
 <Heading label={end?'Son durak':'Bulunduğunuz durak'} name={name}/>
 {end?<div className="exit">{icon('sag')}Lütfen inin</div>:
 <div className="door">{icon(id)}<div>Kapılar<div>{id==='sol'?'Solda':'Sağda'} açılır</div></div></div>}
 </div>
 <div className="bottom">
 {icon('aktarma')}Aktarma{transfers.map(badge)}
 <div className="features">{end?<>{icon('gokdere')}Gökdere Ulaşım</>:<>{icon('sandalye','Tekerlekli sandalye')}{icon('bisiklet','Bisiklet')}{icon('bebek','Bebek arabası')}</>}</div>
 </div>
 </>
}
function Detail({text}:{text:string}){
 const box=useRef<HTMLDivElement>(null)
 useLayoutEffect(()=>{
  const el=box.current!
  let active=true
  let motion:Animation|undefined
  document.fonts.ready.then(()=>{
   const extra=el.scrollWidth-el.clientWidth
   if(!active || extra<=0 || matchMedia('(prefers-reduced-motion: reduce)').matches)return
   const steps=Math.ceil(extra/32)
   const frames=Array.from({length:steps+1},(_,i)=>({
    transform:'translateX('+(-extra*i/steps)+'px)',offset:(i+4)/(steps+8)
   }))
   motion=el.firstElementChild!.animate([frames[0]!,...frames,frames[steps]!].map((frame,i)=>({...frame,offset:i===0?0:i===steps+2?1:frame.offset})),{duration:(steps+8)*320,direction:'alternate',iterations:Infinity})
  })
  return ()=>{active=false;motion?.cancel()}
 },[text])
 return <div className="detail" ref={box}><span>{text}</span></div>
}
function Alert({id}:{id:keyof typeof alerts}){
 const {title,message,detail}=alerts[id]
 return <>
 <div className="notice">{badge(route.line)}{id==='ariza'?icon('ariza'):<svg width="72" height="72" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round"><circle cx="12" cy="12" r="10"/><path strokeWidth={id==='iptal'?3:2} d={id==='iptal'?'M5 19L19 5':'M12 11V17M12 7V7.3'}/></svg>}{title}<div>{route.direction} yönü</div></div>
 <div className="message"><div className="big">{message}</div><Detail text={detail}/></div>
 </>
}
export default function Screen({id}:{id:string}){
 return <div className={'screen '+id}>{id==='seyir'?<Travel/>:id in stations?<Station id={id as keyof typeof stations}/>:<Alert id={id as keyof typeof alerts}/>}</div>
}


