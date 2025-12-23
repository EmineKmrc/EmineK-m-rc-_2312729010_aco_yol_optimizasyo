# EmineK-m-rc-_2312729010_aco_yol_optimizasyo
🚑 Karınca Kolonisi Algoritması ile Akıllı Aşı Rota Optimizasyonu
Bu projede, Isparta İl Sağlık Müdürlüğü’ne bağlı gezici sağlık ekiplerinin kırsal alandaki 15 farklı köyde yapacağı aşı programı için en verimli rota belirlenmiştir. Doğadan ilham alan Karınca Kolonisi Optimizasyonu (ACO) kullanılarak, mesafe ve zaman maliyetleri minimize edilmiştir.

Amaç, sağlık ekiplerinin minimum yakıt tüketimiyle maksimum köye ulaşmasını sağlayarak kamu kaynaklarını verimli kullanmaktır.

⚙️ Algoritma Parametreleri
Algoritmanın çalışma performansını belirleyen temel parametreler kullanıcı tarafından arayüz üzerinden değiştirilebilmektedir:
*Karınca Sayısı: 30 (Keşif yapan ajan sayısı)
*İterasyon Sayısı: 60 (Döngü tekrar sayısı)
*Alpha ($\alpha$): 1.0 (Feromonun seçim üzerindeki ağırlığı)
*Beta ($\beta$): 2.0 (Mesafenin/Sezgiselliğin ağırlığı)
*Buharlaşma Oranı: 0.5 (Eski feromon izlerinin silinme hızı)

📌 Amaç Fonksiyonu
Algoritma, Gezgin Satıcı Problemi (TSP) mantığıyla aşağıdaki maliyet fonksiyonunu minimize etmeye çalışır:
Örnek Genetik Algoritma README dosyasındaki sade ve okunaklı formatı baz alarak, matematiksel formülleri LaTeX yerine daha anlaşılır ve standart metin formatında yeniden düzenledim. Bu sayede dosya her türlü platformda (GitHub, VS Code vb.) kusursuz görünecektir.

İşte kopyalayıp yapıştırabileceğin güncel sürüm:

🚑 Karınca Kolonisi Algoritması ile Akıllı Aşı Rota Optimizasyonu
Bu projede, Isparta İl Sağlık Müdürlüğü’ne bağlı gezici sağlık ekiplerinin kırsal alandaki 15 farklı köyde gerçekleştireceği aşı programı için en verimli rota belirlenmiştir. Doğadan ilham alan Karınca Kolonisi Optimizasyonu (ACO) kullanılarak, mesafe ve zaman maliyetleri minimize edilmiştir.

Amaç, sağlık ekiplerinin minimum yakıt tüketimiyle maksimum sayıda köye ulaşmasını sağlayarak kamu kaynaklarını verimli kullanmaktır.

⚙️ Algoritma Parametreleri
Algoritmanın çalışma performansı, arayüz üzerindeki kontrol paneli aracılığıyla şu parametrelerle optimize edilebilir:

Karınca Sayısı: 30 (Sanal keşif yapan ajan sayısı)

İterasyon Sayısı: 60 (Döngünün kaç kez tekrarlanacağı)

Alpha (Alfa): 1.0 (Feromon yoğunluğunun seçim üzerindeki ağırlığı)

Beta (Beta): 2.0 (Mesafenin/Sezgiselliğin seçim üzerindeki ağırlığı)

Buharlaşma Oranı: 0.5 (Eski yollardaki feromon izlerinin silinme hızı)

📌 Amaç Fonksiyonu
Algoritma, Gezgin Satıcı Problemi (TSP) modelini kullanarak toplam rota uzunluğunu minimize etmeyi hedefler:

Toplam Rota Uzunluğu = (Köyler Arası Mesafelerin Toplamı) + (Merkeze Dönüş Mesafesi)

Mesafe Verisi: Google Maps API üzerinden çekilen iki nokta arasındaki gerçek sürüş mesafesidir.

Hedef: Tüm noktaları birer kez ziyaret edip merkeze dönen en kısa döngüyü bulmaktır.

📁 Dosya Yapısı
Proje, profesyonel yazılım standartlarına uygun olarak modüler bir yapıda tasarlanmıştır:

Dosya / Klasör	Açıklama
main.py	Streamlit arayüzünü ve tüm modül akışını yöneten ana dosya.
core/ant_algorithm.py	Karınca Kolonisi Algoritması'nın matematiksel çekirdek sınıfları.
core/matrix_utils.py	Google Maps API ile mesafe matrisi oluşturma araçları.
data/coordinates.py	Isparta merkez ve hedef 15 köyün hassas GPS koordinatları.
visual/plotting.py	İnteraktif harita ve grafik çizim kodları.

🧪 Algoritma Mekanizması
1. Şehirler Arası Çekicilik
Mesafe ne kadar azsa, o yolun karıncalar tarafından tercih edilme (çekicilik) değeri o kadar artar:
Çekicilik = 1 / Mesafe

2. Olasılıksal Seçim
Bir karınca bulunduğu noktadan bir sonraki noktaya geçerken şu kriterleri değerlendirir:
Mevcut yoldaki Feromon Yoğunluğu
Yolun Kısalığı (Çekicilik)

3. Feromon Güncelleme ve Buharlaşma
Kısa yollardan geçen karıncalar yola daha fazla iz (feromon) bırakır. Ancak her iterasyonda feromonlar belirli bir oranda buharlaşır; bu sayede algoritma sadece eski iyi yollara takılıp kalmaz, yeni yolları da keşfeder.

🔄 Uygulama İşleyişi
Mesafe Verisi: Google Maps API aracılığıyla noktalar arası gerçek yol mesafeleri hesaplanır.

Hesaplama: Karıncalar belirlenen iterasyon boyunca feromon izlerini takip ederek en kısa yolu arar.

Görselleştirme: Elde edilen en verimli rota Folium haritası üzerinde interaktif olarak sunulur.

Analiz: Mesafedeki iyileşme süreci grafik ile raporlanır.
