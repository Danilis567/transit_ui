from pathlib import Path as P
from PIL import Image
from zipfile import ZipFile
import sys,base64,json
dest=P(sys.argv[1])
a=Image.open('work/long.png').convert('RGB')
b=json.loads(P('work/bounds.json').read_text())
cuts=[0,1,2,4,6,7,10,11,14,16,17,19,21,23,24,25]
names='Kapak Kapı-üstü Amblem Hat-renkleri Tipografi Simgeler Meydan Seyir Duraklar Tavan-ekranı Dikey-rota Kapı-yönü Sefer-uyarıları Kare-uyarılar Kapanış'.split()
with ZipFile(dest/'Gokdere-Behance.zip','w') as z:
 for i,name in enumerate(names):
  f=P('work')/f'{i+1:02d}-{name}.jpg'
  a.crop((0,b[cuts[i]],1920,b[cuts[i+1]])).save(f,quality=96,subsampling=0)
  z.write(f,f.name)
a.resize((960,10153),Image.Resampling.LANCZOS).save(dest/'Sunum.jpg',quality=94)
s=P('logo/index.html').read_text().replace('<link rel="stylesheet" href="sunum.css">','<style>'+P('logo/sunum.css').read_text()+'</style>')
for f in P('logo/gorsel').iterdir():
 if 'gorsel/'+f.name in s:
  mime={'.png':'image/png','.woff2':'font/woff2','.svg':'image/svg+xml'}[f.suffix]
  s=s.replace('gorsel/'+f.name,'data:'+mime+';base64,'+base64.b64encode(f.read_bytes()).decode())
(dest/'Gokdere-Sunum.html').write_text(s)
