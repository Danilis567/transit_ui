from pathlib import Path as P
for k in ['boyut-kurallari','denetim']:
 p=P('docs/'+k+'.md')
 s=p.read_text()
 for a,b in [('133','132'),('150 px | 650','150 px | 620'),('164 px | 710','164 px | 680'),('650 ağırlığında','620 ağırlığında'),('710 ağırlığında','680 ağırlığında'),('97 px','96 px'),('124 px','123 px'),('38,25','36,97'),('60 / 80','58 / 80'),('46 / 60','44 / 60'),('38 / 52','36 / 52'),('76 / 96','72 / 96'),('png | 38','png | 36'),('png | 46','png | 44')]:s=s.replace(a,b)
 p.write_text(s)
p=P('work/base.html')
p.write_text(p.read_text().replace('Seyirde 132 px, durakta 133 px kullanılır.', 'Durak adlarında 132 px kullanılır. Yazı ağırlığı seyirde 620, durakta 680 olur.').replace('font-weight:710','font-weight:680'))
p=P('work/build.py')
p.write_text(p.read_text().replace("'133px'","'132px'"))
