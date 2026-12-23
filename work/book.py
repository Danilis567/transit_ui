from pathlib import Path as P
import json,shutil
root=P('logo')
assets=root/'gorsel'
assets.mkdir(exist_ok=True)
for f in P('assets').iterdir():
 if f.suffix in ['.woff2','.svg','.txt'] and not f.name.startswith('logo-'):shutil.copy2(f,assets/f.name)
for prefix,base in [('serit',P('.')),('kare',P('kare'))]:
 for folder in ('png','arac'):
  for f in (base/folder).glob('*.png'):shutil.copy2(f,assets/(prefix+'-'+folder+'-'+f.name))
lines=json.loads(P('assets/renk.json').read_text(encoding='utf-8-sig'))
def img(f,alt):return f'<img src="gorsel/{f}" alt="{alt}">'
mark=img('gokdere.svg','Gökdere Ulaşım amblemi')
white=img('gokdere-beyaz.svg','Gökdere Ulaşım amblemi')
def cover():
 paths=''
 for i,l in enumerate(lines):
  x=604+i*86;y=110+i*86
  paths+=f'<path d="M{x} 900 V{y+220} Q{x} {y+180} {x+28} {y+152} L{x+152} {y+28} Q{x+180} {y} {x+220} {y} H1280" stroke="{l["renk"]}" stroke-width="69" fill="none"/>'
  paths+=f'<circle cx="1212" cy="{y}" r="24" fill="#f7f8f5" stroke="#101215" stroke-width="9"/>'
 return '<svg class="tracks" viewBox="0 0 1280 750" aria-hidden="true">'+paths+'</svg>'
def chapter(i,cat,title,copy):
 return f'<section class="chapter"><div><small>{cat}</small><h2>{title}</h2></div><p>{copy}</p></section>'
def mock(f,k,desc):
 return '<figure class="photo">'+img(f+'-arac-'+k+'.png',desc)+'</figure>'
def screen(f,k):
 names=dict(seyir='Sonraki durak Meydan',sol='Meydan · Sol kapı',sag='İskele · Sağ kapı',terminal='Denizpark · Son durak',iptal='Sefer iptali',anons='İskele durağı kapalı',ariza='Teknik arıza')
 return '<figure class="panel">'+img(f+'-png-'+k+'.png',names[k])+'</figure>'
def strip(*ids):return '<div class="strips">'+''.join(screen('serit',k) for k in ids)+'</div>'
def squares(*ids):return '<div class="squares">'+''.join(screen('kare',k) for k in ids)+'</div>'
def grid():
 return '<svg class="grid" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width=".034" aria-hidden="true">'+''.join(f'<path d="M{i} 0V24 M0 {i}H24"/>' for i in range(25))+'<circle cx="12" cy="12" r="11" stroke-width=".065"/><path d="M0 24L24 0M0 0L24 24M0 12H24M12 0V24" stroke-width=".065"/></svg>'
colors=''.join(f'<div style="background:{l["renk"]};color:{l["yazi"]}"><b>{l["kod"]}</b><span>{l["renk"]}</span></div>' for l in lines)
icons=''.join('<figure>'+img(k+'.svg',n)+'<figcaption>'+n+'</figcaption></figure>' for k,n in zip('aktarma sandalye bisiklet bebek sol sag ariza'.split(),['Aktarma','Tekerlekli sandalye','Bisiklet','Bebek arabası','Sol kapı','Sağ kapı','Arıza']))
page=f'''<!doctype html>
<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Gökdere Ulaşım · Görsel kimlik ve yolcu bilgilendirme tasarımı</title><link rel="stylesheet" href="sunum.css"></head>
<body><main>
<header>{cover()}<div class="identity">{mark}<h1>Gökdere<br>Ulaşım</h1><p>Tramvay ağı için görsel kimlik<br>ve yolcu bilgilendirme sistemi</p></div><small>Konsept tasarım　2026</small></header>
{mock('serit','seyir','Kapı üstünde Meydan durağını gösteren şerit ekran')}
{chapter('01','Görsel kimlik','İki kıyı,<br>bir işaret.','Gökdere, içinden geçen derenin iki kıyısına kurulmuş kurgusal bir şehir. Amblemde kıyıları iki dolu parça, aralarındaki su yolunu ise daireyi çapraz kesen boşluk anlatıyor.')}
<div class="duo"><div class="drawing"><div>{mark}{grid()}</div><small>24 × 24 birim</small></div><div class="red">{white}</div></div>
{chapter('02','Hat sistemi','Beş hat,<br>beş renk.','Kırmızı T1, yolculuk boyunca ekranın solunda kalıyor. Aktarma noktalarında diğer hatlar renkli daireler içinde gösteriliyor. Her rengin içinde bir kod var. Böylece yolcu, birbirine yakın görünen renkleri de ayırt edebiliyor.')}
<div class="colors">{colors}</div>
<div class="type"><small>Tipografi</small><div class="spec">Çınarönü</div><div class="pair"><div><b>Public Sans</b><p>Durak adları ve yolcu mesajları</p></div><span>Çç Ğğ Iı İi Öö Şş Üü</span></div><div class="pair"><div><b>Inter</b><p>Hat kodları ve eş genişlikli rakamlar</p></div><span>14.26　23 °C</span></div></div>
{chapter('04','Simgeler','Kapı hangi<br>tarafta?','Okun yönü, kapının hangi tarafta açılacağını gösteriyor. Sarı zemin bu bilgiyi diğer simgelerden ayırıyor. Erişim ve aktarma simgeleri aynı 24 birimlik ızgarada, iki birim kalınlığında çizgilerle kuruldu.')}
<div class="iconstudy"><div>{grid()}{img('sol.svg','Sol kapı simgesinin çizimi')}</div><div>{img('sag.svg','Sağ kapı')}<strong>Kapılar<br>sağda açılır</strong></div></div>
<div class="icons">{icons}</div>
{mock('serit','sol','Meydan durağında solda açılan kapıların üzerindeki ekran')}
{chapter('05','Kapı üstü','Meydan’a<br>yaklaşırken','Yolcu kapıya bakınca önce sıradaki durağı görüyor. Altındaki çizgi, Kemer ve Çınarönü’nden geçildiğini gösteriyor. Meydan’ın çift halkasından sonra çizgi İskele ve Denizpark’a kadar kesintisiz sürüyor.')}
{strip('seyir')}
<div class="detail"><div>{img('sol.svg','Sol kapı')}<b>Solda açılır</b></div><div><small>Meydan’da aktarma</small><div class="disks"><b>T2</b><b>T4</b></div></div></div>
{chapter('06','Durakta','Kapı açılınca','Araç durduğunda güzergâhın yerini kapı yönü ve aktarmalar alıyor. Meydan’da soldan, İskele’de sağdan iniliyor. Denizpark’ta sarı kapı uyarısı yerini son durak çağrısına bırakıyor.')}
{strip('sol','sag','terminal')}
{mock('kare','seyir','Tavana asılı kare ekranda varış saatleri ve aktarma hatları')}
{chapter('07','Tavan ekranı','Aynı yolculuk,<br>dikey rota.','Kare ekranda saatler solda, durak adları ortada, aktarma hatları sağda sıralanıyor. Saat 14.26’da Meydan’a iki dakika var. 14.28’de aynı durak adı, bu kez kapı bilgisiyle birlikte görünüyor.')}
{squares('seyir','sol')}
{mock('kare','sol','Meydan durağındaki kare ekranın yolcu açısından görünümü')}
{squares('sag','terminal')}
{chapter('08','Sefer uyarıları','Şimdi ne<br>yapmalıyım?','Renkli şerit olayın hangi araç, sefer ya da durağı etkilediğini söylüyor. En büyük satırda yolcunun yapacağı işlem var. İskele kapalıysa önce Meydan’da inme talimatı, ardından 400 metrelik yürüyüş tarifi okunuyor.')}
{strip('ariza','iptal','anons')}
{squares('ariza','iptal','anons')}
<footer>{white}<strong>Gökdere Ulaşım</strong><small>Görsel kimlik ve yolcu bilgilendirme sistemi</small><div class="signature">Halil Anık</div></footer>
</main></body></html>'''
(root/'index.html').write_text(page)


