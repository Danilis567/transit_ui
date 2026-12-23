import {route as r,stations,alerts,times} from './data'
import './tokens.css'
import './screens.css'
const badge=(code:string)=><span key={code} className={'disk '+code}>{code}</span>
const icon=(s:string,alt='')=><img key={s} src={'./assets/'+s+'.svg'} alt={alt}/>
function transfers(id:keyof typeof stations){return stations[id].transfers.map(badge)}
export default function Screen({id}:{id:string}){
 const stop=stations[id as keyof typeof stations],alert=alerts[id as keyof typeof alerts],end=id==='terminal'
 return <div className={'sq '+id}>
 <div className="cap">{badge(r.line)}<div>{r.direction} yönü</div><time>{id==='sol'?times[2]:id==='sag'?times[3]:end?times[4]:r.time}</time></div>
 {id==='seyir'?<div className="trip">{r.stops.map((name,i)=>{
 const active=i===r.active
 return <div className={'leg '+(active?'active':i<r.active?'past':'')} key={name}><time>{times[i]}</time><i/><div>{active&&<small>Sonraki durak</small>}{name}</div><div className="links">{i>=2&&transfers((['sol','sag','terminal'] as const)[i-2])}</div></div>
 })}</div>:stop?<div className="stop">
 <div className="place"><small>{end?'Son durak':'Bulunduğunuz durak'}</small>{stop.name}</div>
 <div className="door">{icon(end?'sag':id)}{end?'Lütfen inin':id==='sol'?'Kapılar solda açılır':'Kapılar sağda açılır'}</div>
 <div className="change">{icon('aktarma')}Aktarma<div className="links">{transfers(id as keyof typeof stations)}</div></div>
 <div className="access">{icon('sandalye','Tekerlekli sandalye')}{icon('bisiklet','Bisiklet')}{icon('bebek','Bebek arabası')}</div>
 </div>:<div className="warning"><div className="ribbon">{id==='ariza'?icon('ariza'):<svg width="90" height="90" viewBox="0 0 24 24" stroke="white" fill="none" strokeWidth="2" strokeLinecap="round"><circle cx="12" cy="12" r="10"/><path strokeWidth="3" d={id==='iptal'?'M5 19L19 5':'M12 11V17M12 7V7.1'}/></svg>}{alert.title}</div><div className="copy"><strong>{alert.message}</strong><div>{alert.detail}</div></div></div>}
 <div className="foot">{icon('gokdere')}Gökdere Ulaşım<time>{r.temperature}</time></div>
 </div>
}

