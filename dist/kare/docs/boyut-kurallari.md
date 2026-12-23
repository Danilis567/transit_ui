# Gökdere Ulaşım · Boyut kuralları

Tuval 1920 × 360 piksel, oran 16∶3. Dört kenarda 24 piksel bırakınca 1872 × 312 piksel kalır. Her durumda en çok altı bilgi grubu kullanın. Tuvali yeniden akıtmayın. İnceleme sayfasındaki yakınlaştırma bu değerleri değiştirmez.

## Okuma mesafesi

Fiziksel panel ölçüsü bilinmediğinden örnek hesapta etkin genişliği 960 mm aldık. Piksel adımı 960 / 1920 = 0,5 mm olur. Tasarım hedefi olarak ana bilgi için 6 metrede, ikincil bilgi için 3 metrede en az 20 yay dakikası seçtik. Bu bir saha ölçümü değildir.

Gerekli büyük harf yüksekliği = 2 × mesafe (mm) × tan(10 × π / 10800) / piksel adımı (mm). Yukarı yuvarlandığında 6 metrede 70 px, 3 metrede 35 px, 1 metrede 12 px gerekir. Durak adında ayrıca 96 px alt sınırı geçerlidir. Gerçek genişlik 699 mm altındaysa 96 px büyük harf 6 metrede bu açıyı karşılamaz. Gerçek panelde parlama ve eğik bakış altında sınayın.

## Public Sans ve Inter

| Bilgi | Aile | Boyut / satır | Ağırlık |
|---|---|---|---|
| Sonraki durak adı | Public Sans | 132 / 150 px | 620 |
| Durak adı | Public Sans | 132 / 160 px | 680 |
| Uyarı başlığı | Public Sans | 118 / 134 px | 670 |
| Uyarı açıklaması | Public Sans | 58 / 72 px | 630 |
| Yön ve kapı uyarısı | Public Sans | 58 / 80 px | 690 |
| Şema ve aktarma | Public Sans | 44 / 60 px | 590, etkin durak 760 |
| Yardımcı etiket | Public Sans | 36 / 52 px | 650, kapıda 560 |
| Saat ve sıcaklık | Inter | 58 / 80 ve 44 / 60 px | 660 ve 560 |
| Ana hat ve aktarma kodları | Inter | 72 / 96 ve 44 / 60 px | 750 ve 710 |

Türkçe dil etiketini ve her iki ailenin Latin ile genişletilmiş Latin dosyalarını kullanın. Saat, sıcaklık ve hat kodlarında eş genişlikli rakamları açın. Durak adlarını doğal yazımıyla koruyun. Üst etiketlerde Türkçe büyük harf dönüşümü uygulayın. Uzun adlarda önce komşu alanı boşaltın. Harfleri yatay sıkıştırmayın.

Amblem ve yedi simge 24 birimlik ortak kareye uyuyor. Ekranda simgeler 48 px, kapı ve arıza simgeleri 72 px olmalı.

## Tipografi ölçümü

Edge üzerinde seyirde M ve H 96 px, diğer durak adlarında 96 px ölçüldü. 132 px boyutta İ noktası tabanın 123 px üstüne, ğ harfi 23 px altına uzanıyor. Saatte on rakamın her biri 36,97 px genişliğinde. Yedi durumun görüntüsünde başlıklar, Türkçe işaretler ve şema ayrı ayrı kontrol edildi.


Uyarı bandında T1 kodu 36 px, rozet çapı 72 px olur.

