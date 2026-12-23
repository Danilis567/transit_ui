from pathlib import Path as P
def read(f):return P(f).read_text(encoding='utf-8-sig')
def save(f,s):P(f).write_text(s,encoding='utf8')
for f in P('docs').glob('*.md'):
 s=read(f).replace('İkiyaka','Gökdere').replace('ilk logo önerisinin kıvrımlarını','amblemin yumuşak dönüşlerini').replace('Üç logo ve yedi simge','Amblem ve yedi simge')
 if f.name=='logo-analiz.md':
  a=s.splitlines()
  a[2]='Gökdere, adını içinden geçen dereden alan kurgusal bir kent. Gökdere Ulaşım, kentin tramvay ağını işleten kuruluş.'
  s='\n'.join(a[:16])+'''

## Geçit · Seçilen ikinci işaret

Daire kent sınırını, içinden geçen boşluk Gökdere’yi temsil eder. İlk çizimdeki çapraz eksen ve iki parçalı siluet korunur. Yeni çizimde su yolunun köşeleri yumuşar. Ortadaki yatay bölüm tramvay güzergâhının düz kesitini çağrıştırır.

## Uygulama

24 × 24 birimlik kare içinde, merkezde 4 birim açık kanal bırakılır. Amblemin çevresinde en az 4 birim boşluk korunur. 24 pikselde yalnızca amblem kullanılır. Peron levhasında kurum adı Inter ile yazılır. Hat kodlarıyla karışmaması için işaret ayrı bir daireye alınmaz. Açık yüzey ve T4 üzerinde siyah, koyu yüzey ve diğer hat renklerinde beyaz kullanılır.
'''
 save(f,s)
path='M1.95 16.47A11 11 0 0 1 19.5 3.95L14.9 8.55Q13.45 10 11.4 10H10.5Q8.42 10 6.95 11.47Z'
save('assets/gokdere.svg',f'<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24"><title>Gökdere Ulaşım</title><path d="{path}"/><path transform="rotate(180 12 12)" d="{path}"/></svg>')
s=read('work/base.html')
s=s[:s.index(";['Karşıyaka")] + ''';['Gökdere Ulaşım','Koyu zemin','İlk çizim'].forEach((name,i)=>{
let url=i===2?'assets/logo-2.svg':'assets/gokdere.svg'
$('#logos').innerHTML+='<article><div class="stage"><img src="'+url+'" alt="'+name+'"><img src="'+url+'" alt="24 piksel"><span>'+['Güncel amblem','Beyaz uygulama','02 / Geçit'][i]+'</span></div><h3>'+name+'</h3><p>'+['İki kıyı arasındaki boşluk, kente adını veren derenin kıvrımını izler.','Tek renkli amblem, koyu hat renklerinde beyaz kullanılır.','Seçtiğiniz ikinci logonun dairesi ve çapraz geçişi yeni çizimde korundu.'][i]+'</p><a download href="'+(i===1?'assets/gokdere-beyaz.svg':url)+'">SVG indir ↓</a></article>'
})
''' +s[s.index("$('#bg').onchange"):]
save('assets/gokdere-beyaz.svg',read('assets/gokdere.svg').replace('<svg ','<svg fill="white" '))
s=s.replace('İkiyaka','Gökdere').replace('logo-1.svg','gokdere.svg').replace('Logo seçenekleri','Amblem').replace('Zemin &nbsp;', 'Güncel amblemin zemini &nbsp;').replace("document.querySelectorAll('.stage')","document.querySelectorAll('article:first-child .stage')").replace('</style>','article:nth-child(2) .stage{background:#101215;color:white}article:nth-child(2) img{filter:invert(1)}h1{font-size:6.1vw}</style>')
save('work/base.html',s)
save('work/check.cjs',read('work/check.cjs').replace("await p.locator('button').last().click();",""))
