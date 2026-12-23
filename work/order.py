import re,json
from pathlib import Path as P
from PIL import Image
root=P('public/images/projects/gokdere')
Image.open('../tabela/work/kapak-neon.png').save(root/'gokdere-kapak.webp',quality=97)
order=['kron','vello','kavra','gokdere','monolotith','lupuk']
row=['lupuk','gokdere','vello','kron','kavra','monolotith']
for i,k in enumerate(order):
 f=P('content/projects/'+k+'.json')
 s=f.read_text(encoding='utf-8-sig')
 for field,n in [('order',i+1),('showcaseOrder',row.index(k))]:
  s=re.sub('("'+field+'": *)[0-9]+',lambda m:m[1]+str(n),s)
 if k=='gokdere':
  j=json.loads(s)
  d=j['layout']['value']
  d['finalScreens'].insert(0,dict(id='gokdere-yolculuk',image=j['cover'],size='full',label='Kapı üstünde seyir ekranı',caption='Meydan yaklaşırken T1 hattı ve sonraki duraklar.',bgTint='#F7F8F5'))
  j['cover']='/images/projects/gokdere/gokdere-kapak.webp'
  d['coverAlt']='Kırmızı zeminde Gökdere Ulaşım amblemi ve T1 tramvayının yolcu ekranı'
  s=json.dumps(j,ensure_ascii=False,indent=2)
 f.write_text(s,encoding='utf8')
