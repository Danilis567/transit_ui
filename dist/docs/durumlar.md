# Gökdere Ulaşım · Kapı üstü ekran durumları

Yolcu önce bulunduğu yeri veya yapacağı işi, ardından yönü ve bağlantıları okumalı. Dört yerleşimden yedi bağımsız görüntü üretilir. Galerideki notlar, büyütme araçları ve sayfa başlıkları araç ekranına girmez.

## Ortak ölçüler

Tuval 1920 × 360 px. Her kenarda 24 px bırakılır. İçerik alanı 1872 × 312 px kalır. İnceleme için bütün tuval orantılı ölçeklenebilir. Yazı ve işaretler kendi konumlarını korur. Şemalar yerleşim kararlarını gösterir, ölçekli değildir.

[Boyut kuralları](boyut-kurallari.md) uyarınca ana metinlerde Public Sans, sayısal göstergelerde Inter kullanılır. Kapı ve arıza işaretleri 72 px, diğer simgeler 48 px genişliktedir. [Hat kodları](renk-testleri.md) renk değişse de görünür kalır.

## 1 · Seyir

Öncelik sırasıyla sonraki durak, hat ve yön, kısa güzergâh, saat ve sıcaklıktır. Beş bilgi grubu vardır.

~~~text
A   ┌───────────┬───────────────────────────────┬─────────┐
    │ Hat       │ Sonraki durak                 │ Saat    │
    │ Yön       │ DURAK ADI                     │ Sıcaklık│
    ├───────────┴───────────────────────────────┴─────────┤
    │   Geçilen ····· ◎ Etkin ━━━ ○ Sonraki ━━━ ○ İleri │
    └─────────────────────────────────────────────────────┘

B   ┌───────────────────────────────┬─────────────────────┐
    │ Sonraki durak                 │ Hat ve yön          │
    │ DURAK ADI                     │ ··· ◎ ━ ○ ━ ○       │
    │ Saat ve sıcaklık              │ Kısa şema           │
    └───────────────────────────────┴─────────────────────┘

C   ┌─────────────────────────────────────────────────────┐
    │ Geçilen ··· ◎ Etkin ━━━ ○ Sonraki ━━━ ○ İleri      │
    ├─────────────────────────────┬───────────────────────┤
    │ Sonraki durak · DURAK ADI   │ Hat, yön, saat, ısı   │
    └─────────────────────────────┴───────────────────────┘
~~~

**A seçildi.** Alt sıranın tamamı yatay güzergâha ayrılır. B seçeneğinde durak adları sıkışır. C seçeneğinde şema, uzaktan önce okunması gereken durak adının önüne geçer.

Geçilen bölümün çizgisi ve düğümleri solar. Seyirde etkin halka, büyük başlıkta yazan yaklaşılmakta olan durağı gösterir. İlerideki duraklar daha küçük halkalarla ayrılır. Bütün adlar yatay okunur. Etkin durak, hareket kapalıyken de ayırt edilir.

## 2 · Durakta

Sol ve sağ kapı için iki ayrı görüntü vardır. Dört temel grup durak adı, kapı yönü, aktarmalar ve erişim olanaklarıdır. Hat ve yön birlikte beşinci grup olabilir.

~~~text
A   ┌─────────────┬───────────────────────────────────────┐
    │ Kapı yönü   │ DURAK ADI                             │
    │ Ok ve yazı  │ Aktarmalar             Erişim         │
    └─────────────┴───────────────────────────────────────┘

B   ┌─────────────────────────────────┬───────────────────┐
    │ DURAK ADI                       │ Kapı oku ve yönü  │
    ├─────────────────────────────────┴───────────────────┤
    │ Aktarma ve hat kodları             Erişim simgeleri │
    └─────────────────────────────────────────────────────┘

C   ┌─────────────────────────────────────────────────────┐
    │                  DURAK ADI                          │
    ├───────────────┬───────────────────────┬─────────────┤
    │ Aktarmalar    │ Kapı oku ve yönü      │ Erişim      │
    └───────────────┴───────────────────────┴─────────────┘
~~~

**B seçildi.** Yolcu soldan başlayarak durağı doğrular, hemen yanında çıkış yönünü görür. C seçeneğinde kapı uyarısı ikincil bilgilerle yarışır. Sol ve sağ örneklerinde uyarının yeri sabittir. Yön, ekrana bakan yolcuya göre ok ve “Sol” veya “Sağ” sözcüğüyle belirtilir. Tekerlekli sandalye, bisiklet ve bebek arabası ayrı işaretlerle tek grup oluşturur.

## 3 · Son durak

Durak adı, iniş talimatı ve aktarma bilgisi üç temel gruptur. Hattın kimliği korunabilir. İleriye uzanan çizgi veya sonraki durak gösterilmez.

~~~text
A   ┌─────────────────────────────────────────────────────┐
    │ Son durak, lütfen inin                             │
    ├──────────────────────────────┬──────────────────────┤
    │ DURAK ADI                    │ Aktarmalar           │
    └──────────────────────────────┴──────────────────────┘

B   ┌──────────────┬────────────────────┬─────────────────┐
    │ Aktarmalar   │ DURAK ADI          │ Son durak,      │
    │ Hat kodları  │                    │ lütfen inin     │
    └──────────────┴────────────────────┴─────────────────┘

C   ┌───────────────────────────────┬─────────────────────┐
    │ DURAK ADI                     │ Son durak,          │
    │                               │ lütfen inin         │
    ├───────────────────────────────┴─────────────────────┤
    │ Aktarma ve hat kodları                              │
    └─────────────────────────────────────────────────────┘
~~~

**C seçildi.** Durak adı ve “Son durak, lütfen inin” aynı bakışta okunur. Alt sırada aktarmalara yer kalır. B seçeneğinde yolcu önce bağlantı seçeneklerini görür.

## 4 · Arıza, iptal ve anons

Üç ayrı görüntüde aynı okuma sırası korunur. Bantta hat rozeti, olayın kapsamı ve yön gösterilir. Ana satır yolcuya yapacağı işlemi, alt satır ise ek bilgiyi verir. Saat, sıcaklık ve durak şeması kaldırılır.

~~~text
A   ┌─────────────────────────────────────────────────────┐
    │ Renkli bant · Hat, olayın kapsamı ve yön           │
    ├─────────────────────────────────────────────────────┤
    │ ANA MESAJ                                           │
    │ İşlemi destekleyen bilgi                             │
    └─────────────────────────────────────────────────────┘

B   ┌──────────────┬──────────────────────────────────────┐
    │ Olay türü    │ ANA MESAJ                            │
    │ Simge        │ Yapılacak işlem                      │
    └──────────────┴──────────────────────────────────────┘

C   ┌─────────────────────────────────────────────────────┐
    │ ANA MESAJ                                           │
    ├───────────────────────────────┬─────────────────────┤
    │ Olay türü ve hat              │ Yapılacak işlem     │
    └───────────────────────────────┴─────────────────────┘
~~~

**A seçildi.** Üst bant olağan akışın değiştiğini duyurur. B seçeneğindeki yan sütunun kapladığı yer ana mesaja kalır. Olay türü bantta yazıyla belirtilir. Arızada seferin durduğu, iptalde hangi seferin etkilendiği ve anonsta yolcudan beklenen davranış açıkça yazılır.

## Hareket ve denetim

Ekranlar kendi kendine değişmez. Etkin halka vurgusu için 320 ms yeterlidir. Uzun metinde önce komşu alan boşaltılır. Gerekirse yalnızca taşan satır kaydırılır. 200–400 ms, kaydırmanın hızlanma ve yavaşlama aralığıdır. Bir cümle bu sürede geçirilmez. Kritik yön ve iniş talimatları sabit kalır.

Her görüntüde ilk ve son harf, Türkçe aksanlar, hat kodları ve dış boşluklar kontrol edilir. Sol ve sağ oklar yazılarıyla eşleştirilir. Geçilen duraklar, etkin halka ve gelecek duraklar renk olmadan da ayırt edilebilmelidir.



Sahil Caddesi ve 400 metrelik yürüyüş, kurgusal kent için örnek verilerdir. İptal yalnızca bu seferi, teknik arıza yalnızca bu aracı etkiler.
