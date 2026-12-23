from pathlib import Path as P
for k in ['boyut-kurallari','durumlar','denetim']:
 p=P('docs/'+k+'.md')
 s=p.read_text().split('## Seyir ekranı güncellemesi')[0]
 if k=='boyut-kurallari':
  s=s.split('## Inter Variable')[0].replace('678 mm altındaysa 99','699 mm altındaysa 96')+'''## Public Sans ve Inter

| Bilgi | Aile | Boyut / satır | Ağırlık |
|---|---|---|---|
| Sonraki durak adı | Public Sans | 132 / 150 px | 680 |
| Durak adı ve ana mesaj | Public Sans | 136 / 160 px, mesajda 164 px | 730 |
| Yön ve kapı uyarısı | Public Sans | 64 / 80 px | 690 |
| Şema ve aktarma | Public Sans | 48 / 60 px | 590, etkin durak 760 |
| Yardımcı etiket | Public Sans | 40 / 52 px | 650, kapıda 560 |
| Saat ve sıcaklık | Inter | 64 / 80 ve 48 / 60 px | 660 ve 560 |
| Ana hat ve aktarma kodları | Inter | 80 / 96 ve 48 / 60 px | 750 ve 710 |

Türkçe dil etiketini ve her iki ailenin Latin ile genişletilmiş Latin dosyalarını kullanın. Saat, sıcaklık ve hat kodlarında eş genişlikli rakamları açın. Durak adlarını doğal yazımıyla koruyun. Üst etiketlerde Türkçe büyük harf dönüşümü uygulayın. Uzun adlarda önce komşu alanı boşaltın. Harfleri yatay sıkıştırmayın.

Amblem ve yedi simge 24 birimlik ortak kareye uyuyor. Ekranda simgeler 48 px, kapı ve arıza simgeleri 72 px olmalı.
'''
 else:
  s=s.replace('uyarınca Inter kullanılır. Durak adı ve ana mesaj 136/160 px, yön ve kapı uyarısı 64/80 px, şema ve aktarmalar 48/60 px, yardımcı etiket 40/52 px olur.', 'uyarınca ana metinlerde Public Sans, sayısal göstergelerde Inter kullanılır.').replace('Yerel Inter','Yerel Public Sans ve Inter').replace('Ana metin 136 px ve 750 ağırlığında.', 'Ana metin seyirde 132 px ve 680 ağırlığında, diğer durumlarda 136 px ve 730 ağırlığında.')
 if k!='durumlar':s+='''
## Tipografi ölçümü

Edge üzerinde seyirde M ve H 96 px, diğer başlıklarda 99 px ölçüldü. 136 px boyutta İ noktası tabanın 127 px üstüne, ğ harfi 24 px altına uzanıyor. Saatte on rakamın her biri 40,8125 px genişliğinde. Yedi durumun görüntüsünde başlıklar, Türkçe işaretler ve şema ayrı ayrı kontrol edildi.
'''
 p.write_text(s)
f=P('work/base.html')
s=f.read_text().replace('Inter · Değişken yazı ailesi','Public Sans + Inter').replace('Durak adları doğal büyük ve küçük harflerle yazılır. Saat ve sıcaklıkta eş genişlikli rakamlar kullanılır.', 'Durak adları ve yolcu mesajları Public Sans ile yazılır. Seyirde 132 px, durakta 136 px kullanılır. Inter, işletme adında ve hat kodlarında kullanılır. Saat ve sıcaklıkta Inter’in eş genişlikli rakamları seçilir.')
css=P('src/tokens.css').read_text().split('.screen')[0].replace('../assets/','assets/')
s=s.replace('</style>',css+'.spec,#yazi strong{font-family:"Public Sans";font-weight:730;letter-spacing:-.033em}pre{overflow:auto;white-space:pre}</style>')
f.write_text(s)
