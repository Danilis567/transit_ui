from pathlib import Path as P
from zipfile import ZipFile,ZIP_DEFLATED
from PIL import Image
import sys
out=P(sys.argv[1])
with ZipFile(out/'Gokdere-Tramvay.zip','w',ZIP_DEFLATED) as z:
 for base in ['dist','src','assets','docs','png','arac','brand.html','index.html','tsconfig.json','vite.config.ts','package.json','package-lock.json','README.md','work/tram.py']:
  f=P(base)
  for q in ([f] if f.is_file() else f.rglob('*')):
   if q.is_file():z.write(q,'Galeri/'+q.relative_to('dist').as_posix() if base=='dist' else 'Kaynak/'+q.as_posix())
with ZipFile(out/'Gokdere-Tramvay.zip') as z:
 assert z.testzip() is None
 print(len(z.namelist()))
for d in ['png','arac']:
 for f in (out/'Galeri'/d).glob('*.png'):
  a=Image.open(f);print(f.name,a.size);a.verify()
