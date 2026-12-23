# Hat renklerinin denetimi

Açık zemin #F7F8F5 ve koyu metin #101215 arasındaki kontrast 17,60 kat. Hat kodlarında T4 için #101215, diğerleri için #FFFFFF kullanın. Sarı ile zemin arasındaki kontrast yalnızca 1,48 kat olduğundan T4 rozetine ve çizgisine 3 px koyu kontur ekleyin.

Doğrusal sRGB üzerinde Machado, Oliveira ve Fernandes modelinin tam şiddet matrislerini uyguladık. Sonucu görüntülenebilir aralığa sınırlayıp sRGB'ye dönüştürdük. Aşağıdaki değerler kod yazısı ile dolgu arasındaki bağıl parlaklık kontrastıdır. Her iki parlaklığa 0,05 eklenerek yüksek değer düşük değere bölündü.

| Hat | Dolgu | Olağan | Protanopi | Döteranopi | Tritanopi |
|---|---|---:|---:|---:|---:|
| T1 | #CF132D | 5,55 | 8,17 | 4,58 | 4,86 |
| T2 | #0068D0 | 5,40 | 4,69 | 5,77 | 4,56 |
| T3 | #007F60 | 4,99 | 4,62 | 5,33 | 4,83 |
| T4 | #FFC600 | 11,91 | 10,86 | 12,57 | 10,89 |
| T5 | #531576 | 12,09 | 11,88 | 11,68 | 11,65 |

Tritanopi benzetiminde T2 (#008292) ve T3 (#008076) birbirine yaklaşıyor. Kırmızı ve yeşil de ilk iki benzetimde kahverengiye kayıyor. Her çizginin başında ve aktarma noktasında kodu gösterin. Durak durumunu ayrıca halka, dolgu ve çizgi biçimiyle ayırın. Renk örnekleri assets/renk.json dosyasında yer alır. Benzetim gerçek yolcu denemesinin yerini tutmaz.
