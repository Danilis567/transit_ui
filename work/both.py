from pathlib import Path as P
import sys,zipfile
from PIL import Image
out=P(sys.argv[1])
with zipfile.ZipFile(out/'Gokdere-Iki-Format.zip','w',zipfile.ZIP_DEFLATED) as z:
 for p in P('dist').rglob('*'):
  if p.is_file():z.write(p,'Galeri/'+p.relative_to('dist').as_posix())
 for base in [P('.'),P('kare')]:
  for file in ['src','assets','docs','arac','png','brand.html','index.html','package.json','package-lock.json','tsconfig.json','vite.config.ts','work/tram.py','README.md']:
   d=base/file
   for p in ([d] if d.is_file() else d.rglob('*')):
    if p.is_file():z.write(p,'Kaynak/'+p.as_posix())
with zipfile.ZipFile(out/'Gokdere-Iki-Format.zip') as z:assert z.testzip()==None
for p in (out/'Galeri/kare/png').glob('*.png'):assert Image.open(p).size==(1080,1080)
