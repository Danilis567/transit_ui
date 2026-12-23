import json
from pathlib import Path as P
from PIL import Image
f=P('content/projects/gokdere.json')
j=json.loads(f.read_text())
v=j['layout']['value']
for a in v['wireframesScreens']:a['size']='full'
x=v['finalScreens']
x[2].update(size='full',label='Seyirden durağa',caption='14.26’da Meydan’a iki dakika var. 14.28’de ekranda kapı yönü ve aktarma bilgisi beliriyor.')
pair=Image.new('RGB',(2280,1160),'#e5e7e4')
for i,k in enumerate(['seyir','sol']):pair.paste(Image.open('../tabela/kare/png/'+k+'.png'),(40+i*1120,40))
pair.save('public/images/projects/gokdere/layout/value/finalScreens/2/ikili.webp',quality=95)
x[2]['image']=x[2]['image'].replace('image.webp','ikili.webp')
del x[3]
for i in range(3,len(x)):
 a=x[i]
 path=P('public'+a['image'])
 target=path.parent.parent/str(i)/('gokdere-'+str(i)+'.webp')
 target.write_bytes(path.read_bytes())
 a.update(image='/'+target.relative_to('public').as_posix(),id='gokdere-finalScreens-'+str(i))
f.write_text(json.dumps(j,ensure_ascii=False,indent=2))
