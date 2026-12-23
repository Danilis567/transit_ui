from pathlib import Path as P
for k in ['boyut-kurallari','denetim']:
 p=P('docs/'+k+'.md')
 s=p.read_text().replace('diğer başlıklarda 96','diğer durak adlarında 96').replace('Durak adı ve ana mesaj | Public Sans | 132 / 160 px, mesajda 164 px | 680 |','Durak adı | Public Sans | 132 / 160 px | 680 |\n| Uyarı başlığı | Public Sans | 118 / 142 px | 670 |\n| Uyarı açıklaması | Public Sans | 42 / 54 px | 560 |').replace('png | 44 px','png | 42 px').replace('diğer durumlarda 132 px ve 680 ağırlığında.', 'durakta ve terminalde 132 px ve 680 ağırlığında. Üç uyarı başlığı 118 px ve 670 ağırlığında.').replace('Uyarı başlıkları 9 px aşağı alındı.', 'Uyarı başlıkları ve açıklamalar birlikte ortalandı.')
 if k=='denetim':s+='\n## Uyarılarda dikey hizalama\n\n112 px renkli bandın altında 248 px açık alan kalır. Görünür metnin üst ve alt boşlukları arızada 38 ve 38 px, iptalde 39 ve 39 px, anonsta 28 ve 27 px ölçüldü. Kesirli piksel yuvarlaması nedeniyle anonsun merkezi hedefin yarım piksel altındadır. Ölçümler bu üç sabit metne aittir.\n'
 p.write_text(s)
