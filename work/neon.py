from pathlib import Path as P
from PIL import Image
import json
t=P('../tabela')
j=json.loads(P('content/projects/kavra.json').read_text(encoding='utf-8-sig'))
d=j['layout']['value']
root=P('public/images/projects/gokdere')
root.mkdir(exist_ok=True,parents=True)
def write(im,path):
 p=root/path;p.parent.mkdir(exist_ok=True,parents=True)
 im.convert('RGB').save(p,quality=94,method=4)
 return '/'+p.relative_to('public').as_posix()
def pic(s):
 if type(s)==int:return Image.open(next((t/'work').glob(f'{s:02d}-*.jpg')))
 return Image.open(t/s)
(root/'logo.svg').write_text((t/'assets/gokdere-beyaz.svg').read_text().replace('="24"','="1024"'))
j.update(title='Gökdere Ulaşım',category='Marka Kimliği / Bilgilendirme Tasarımı',color='#CF132D',textColor='#FFFFFF',order=1,showcaseOrder=5,cover=write(pic('arac/seyir.png'),'cover.webp'),logo='/images/projects/gokdere/logo.svg')
def gallery(name,items):
 return [dict(id=f'gokdere-{name}-{i}',label=label,caption=caption,image=write(pic(s),f'layout/value/{name}/{i}/image.webp'),size=size,bgTint='#F7F8F5') for i,(s,label,caption,size) in enumerate(items)]
d.update(accentTint='#FFF1F3',accentBorder='#F4C1C8',accentInk='#A60E25',coverLabel='Gökdere Ulaşım',tools=['blender','react','typescript'],problemHeading='Kapıya yaklaşırken',problemParagraphs=['Bir tramvay yolcusu için birkaç saniye içinde üç soru öne çıkıyor. Sıradaki durak neresi? Hangi taraftan ineceğim? Hangi hatta geçebilirim? Projenin çıkış noktası, bu bilgileri yolculuğun doğru anında göstermekti.'],solutionHeading='İki ekran, tek güzergâh',solutionParagraphs=['Kapı üstündeki 1920 × 360 piksellik şeritte yolculuk soldan sağa ilerliyor. Tavana asılı kare ekranda ise duraklar yukarıdan aşağıya sıralanıyor. İki ekranda da çift halka yaklaşan durağı, kesikli çizgi geçilen bölümü gösteriyor.'],researchHeading='Yolcu bilgisi',wireframesHeading='Görsel kimlik',wireframesIntro='Kentin iki kıyısını amblemin iki yarısı, aralarından geçen dereyi ise boşluk temsil ediyor. Beş tramvay hattının her birinde renk ve hat kodu birlikte kullanılıyor.',wireframesScreens=gallery('wireframesScreens',[(3,'Gökdere amblemi','İki kıyı arasındaki geçiş.','full'),(4,'Hat renkleri','T1’den T5’e beş ayrı renk ve kod.','full'),(5,'Tipografi','Durak adlarında Public Sans, saat ve hat kodlarında Inter.','half'),(6,'Yön ve erişim simgeleri','24 birimlik ortak çizim alanı.','half')]),finalScreensHeading='Tramvay içinde',finalScreensIntro='Meydan’a yaklaşırken yolcu önce durak adını görüyor. Araç durunca kapının açılacağı taraf sarı bir alanda beliriyor. T2 ve T4 aktarmaları hemen altında yer alıyor.',finalScreens=gallery('finalScreens',[('arac/sol.png','Meydan’da sol kapı','Kapı üzerindeki yatay gösterge.','full'),('kare/arac/seyir.png','Tavan göstergesi','Durak saatleri ve aktarma noktaları.','full'),('kare/png/seyir.png','Seyir halinde','Meydan’a iki dakika kaldı.','half'),('kare/png/sol.png','Durakta','Kapı yönü ve erişim bilgisi.','half'),('kare/arac/sol.png','Yolcu açısından','Tavana asılı panelin çapraz görünümü.','full'),('png/anons.png','Durak kapalıyken','Alternatif iniş noktası ve yürüyüş tarifi.','full')]),fullPresentationHeading='Proje sunumu',learnedHeading='Tasarım süreci',learnedParagraphs=['Konsepti, referansları ve görsel yönü belirledim. Durak adlarının boyutunu, hat rozetlerini ve uyarıların öncelik sırasını revizyonlarla şekillendirdim.','Görsel kimlik, ekran tasarımları, kod ve Blender sahneleri OpenAI Codex ile üretildi. Gökdere ve ulaşım ağı kurgusaldır.'],metaTitle='Gökdere Ulaşım — Yolcu bilgilendirme sistemi · Halil Anık',metaDescription='Gökdere tramvay ağı için görsel kimlik, kapı üstü şerit ekranlar ve kare tavan göstergeleri.',summary='Gökdere, kurgusal bir tramvay ağı için tasarlanan görsel kimlik ve yolcu bilgilendirme sistemi.',coverAlt='Gökdere T1 tramvayında Meydan durağını gösteren kapı üstü ekran',what='Görsel kimlik ve yolcu bilgilendirme sistemi',role='Konsept ve sanat yönetimi',fullPresentationAlt='Gökdere Ulaşım amblemi, hat renkleri, simgeler, araç içi görseller ve ekran tasarımları',fullPresentationImage=write(pic('work/long.png').resize((1280,13537),Image.Resampling.LANCZOS),'layout/value/fullPresentationImage.webp'))
s=json.dumps(j,ensure_ascii=False,indent=2)
assert 'kavra' not in s.lower()
P('content/projects/gokdere.json').write_text(s,encoding='utf8')
