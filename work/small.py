from pathlib import Path as P
for k in ['boyut-kurallari','denetim']:
 p=P('docs/'+k+'.md')
 s=p.read_text()
 for a,b in [('136','133'),('730','710'),('680','650'),('99 px','97 px'),('127 px','124 px'),('harfi 24','harfi 23'),('40,8125','38,25'),('64 / 80','60 / 80'),('48 / 60','46 / 60'),('40 / 52','38 / 52'),('80 / 96','76 / 96'),('png | 40','png | 38'),('png | 48','png | 46')]:s=s.replace(a,b)
 p.write_text(s)
p=P('work/base.html')
p.write_text(p.read_text().replace('durakta 136','durakta 133').replace('font-weight:730','font-weight:710'))
p=P('work/build.py')
p.write_text(p.read_text().replace("'136px'","'133px'"))
