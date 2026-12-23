from pathlib import Path as P
from PIL import Image
import sys,zipfile,shutil
dest=P(sys.argv[1])
out=dest/'Arac-ici'
out.mkdir(exist_ok=True)
sheet=Image.new('RGB',(1932,1092),'#16191c')
for i,base in enumerate([P('.'),P('kare')]):
 for j,shot in enumerate(['seyir','sol']):
  f=base/'arac'/(shot+'.png')
  im=Image.open(f)
  assert im.size==(1920,1080)
  sheet.paste(im.resize((960,540),Image.Resampling.LANCZOS),(972*j,552*i))
  shutil.copy2(f,out/(('Kare' if i else 'Serit')+'-'+shot+'.png'))
sheet.save(dest/'Arac-gorunumleri.jpg',quality=96,subsampling=0)
with zipfile.ZipFile(dest/'Arac-ici.zip','w',zipfile.ZIP_STORED) as z:
 for f in out.glob('*.png'):z.write(f,f.name)
sheet.thumbnail((1160,700))
sheet.save('work/photo-all.jpg',quality=95)
