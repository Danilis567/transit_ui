from pathlib import Path as P
for k in ['boyut-kurallari','denetim','durumlar']:
 p=P('docs/'+k+'.md')
 s=p.read_text().replace('118 / 142 px','118 / 134 px').replace('42 / 50 px | 560','58 / 72 px | 630').replace('png | 42 px','png | 44 px').replace('36 ve 36','28 ve 28').replace('37 ve 37','29 ve 29').replace('26 ve 25','28 ve 28').replace('Kesirli piksel yuvarlaması nedeniyle anonsun merkezi hedefin yarım piksel altındadır. ','').replace('Olay türü, yolcuya etkisi, yapılacak işlem ve gerekiyorsa etkilenen hat gösterilir.', 'Bantta hat rozeti, olayın kapsamı ve yön gösterilir. Ana satır yolcuya yapacağı işlemi, alt satır ise ek bilgiyi verir.').replace('Yolcunun yapacağı işlem','İşlemi destekleyen bilgi').replace('Olay türü ve gerekiyorsa hat kodu','Hat, olayın kapsamı ve yön       ')
 if k=='durumlar':s+='\nSahil Caddesi ve 400 metrelik yürüyüş, kurgusal kent için örnek verilerdir. İptal yalnızca bu seferi, teknik arıza yalnızca bu aracı etkiler.\n'
 if k=='boyut-kurallari':s+='\nUyarı bandında T1 kodu 44 px, rozet çapı 72 px olur.\n'
 p.write_text(s)
