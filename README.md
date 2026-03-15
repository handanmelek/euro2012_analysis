# Euro 2012 Analysis

Bu proje, Euro 2012 veri seti üzerinde takımların gol performansı ve disiplin verilerini inceleyen basit bir veri analizi çalışmasıdır.  
Analizde takımların gol sayıları, sarı kart ve kırmızı kart verileri üzerinden temel karşılaştırmalar yapılmış ve sonuçlar bir grafik ile desteklenmiştir.

## Proje Amacı

Bu çalışmanın amacı, Euro 2012 turnuvasında takımların hücum performansı ile disiplin verileri arasında temel düzeyde bir inceleme yapmaktır.

Bu analizde:
- turnuva ortalamasının üstünde gol atan takımlar belirlenmiştir
- takımlar kırmızı ve sarı kart sayılarına göre sıralanmıştır
- turnuvadaki ortalama sarı kart sayısı hesaplanmıştır
- kırmızı kart sayısına göre gol ortalaması incelenmiştir
- gol sayıları grafikle görselleştirilmiştir

## Kullanılan Teknolojiler

- Python
- pandas
- matplotlib

## Veri Seti

Projede kullanılan veri seti Euro 2012 takım istatistiklerini içermektedir.  
Veri setine GitHub raw bağlantısı üzerinden erişilmiştir.

## Analizde Cevaplanan Sorular

1. Turnuva ortalamasının üstünde gol atan takımlar hangileridir?
2. Takımlar disiplin verilerine göre nasıl sıralanmaktadır?
3. Turnuvadaki ortalama sarı kart sayısı nedir?
4. Kırmızı kart sayısına göre takımların gol ortalaması nasıl değişmektedir?

## Üretilen Çıktılar

Bu proje sonunda:
- veri setinin temel yapısı incelenmiştir
- seçilmiş sütunlar üzerinden anlamlı bir alt veri çerçevesi oluşturulmuştur
- analiz sonuçları terminal çıktısı olarak gösterilmiştir
- `euro2012_goals.png` adlı grafik dosyası oluşturulmuştur

## Proje Dosyaları

- `euro2012_analysis.py` → analiz kodlarının bulunduğu Python dosyası
- `euro2012_goals.png` → takımların gol sayılarını gösteren grafik
- `README.md` → proje açıklama dosyası

## Nasıl Çalıştırılır?

1. Gerekli kütüphaneleri yükleyin:

```bash
pip install pandas matplotlib

##Not:

Bu proje benim ilk veri analizi denemelerimden biridir.  
Kodları yazarken yalnızca çıktıyı almak değil, her adımın neden yapıldığını anlamaya odaklandım.  
İlerleyen projelerde daha kapsamlı analizler ve görselleştirmeler eklemeyi hedefliyorum.