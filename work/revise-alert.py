from pathlib import Path as P
p=P('src/data.ts')
s=p.read_text().split('export const alerts')[0]+'''export const alerts = {
  ariza:{title:'Bu araçta teknik arıza',message:'Araçta bekleyin',detail:'Araç durdu. Lütfen sürücünün anonsunu bekleyin.'},
  iptal:{title:'Bu sefer iptal edildi',message:'Sonraki tramvayı bekleyin',detail:'Denizpark yönündeki diğer T1 seferleri devam ediyor.'},
  anons:{title:'İskele durağı kapalı',message:'Meydan’da inin',detail:'İskele için Sahil Caddesi boyunca 400 m yürüyün.'}
}
'''
p.write_text(s.replace('Araç durdu. Lütfen sürücünün anonsunu bekleyin.', 'Araç durdu. Sürücü sizi bilgilendirecek.'))
p=P('src/Screen.tsx')
s=p.read_text().replace('className="notice">{id','className="notice">{badge(route.line)}{id').replace('<path d={id===','<path strokeWidth={id===\'iptal\'?3:2} d={id===').replace('{route.line} · {route.direction} yönü','{route.direction} yönü')
p.write_text(s)
p=P('src/screens.css')
s=p.read_text().split('/* Görünen')[0]+'''.screen .notice .badge{width:72px;height:72px;font:var(--code);box-shadow:0 0 0 4px white inset}
.screen.ariza .notice .badge{box-shadow:none}
.screen .notice .badge+svg,.screen .notice .badge+img{margin-left:16px}
'''
p.write_text(s)
p=P('src/tokens.css')
p.write_text(p.read_text().replace('560 42px/50px','630 58px/72px').replace('118px/142px','118px/134px'))
