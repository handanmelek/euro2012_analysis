# Euro 2012 veri seti üzerinde takımların gol performansı ve
# disiplin verileri (sarı/kırmızı kartlar) incelenmiştir.
# Bu analizde temel özetler çıkarılmış ve sonuçlar grafikle desteklenmiştir.

# 1. Veri setini yükleme
import pandas as pd
import matplotlib.pyplot as plt

url = "https://raw.githubusercontent.com/zaferdemirkol/HerkesIcinYapayZeka/main/Euro2012.csv"
df = pd.read_csv(url)

# 2. Veri setini tanıma
print("Veri setinin ilk 5 satırı:\n", df.head())
print("\nSütun isimleri:\n", df.columns)
print("\nVeri tipleri:\n", df.dtypes)

# 3. Analiz için gerekli sütunları seçme
analiz_df = df[["Team", "Goals", "Yellow Cards", "Red Cards"]]

# 4. Araştırma soruları

# Soru 1: Turnuva ortalamasının üstünde gol atan takımlar hangileri?
ortalama_gol = analiz_df["Goals"].mean()
print("\nOrtalama gol sayısı:", ortalama_gol)
print("\nGol sayısı ortalamadan büyük olan takımlar:\n", analiz_df[analiz_df["Goals"] > ortalama_gol])

# Soru 2: Takımlar disiplin verilerine göre nasıl sıralanıyor?
kart_siralamasi = analiz_df.sort_values(["Red Cards", "Yellow Cards"])
print("\nKırmızı ve sarı kartlara göre disiplin sıralaması:\n", kart_siralamasi)

# Soru 3: Turnuvadaki ortalama sarı kart sayısı nedir?
ortalama_sari_kart = analiz_df["Yellow Cards"].mean()
print("\nTurnuvadaki ortalama sarı kart sayısı:", ortalama_sari_kart)

# Soru 4: Kırmızı kart sayısına göre gol ortalaması nasıl değişiyor?
kirmizi_karta_gore_gol_ortalamasi = analiz_df.groupby("Red Cards").agg({"Goals": "mean"})
print("\nKırmızı kart sayısına göre takımların ortalama gol sayısı:\n", kirmizi_karta_gore_gol_ortalamasi)

# 5. Görselleştirme
plt.plot(analiz_df["Team"], analiz_df["Goals"])
plt.xlabel("Team")
plt.ylabel("Goals")
plt.title("Euro 2012 Takımlarının Gol Sayıları")

plt.xticks(rotation=90)
plt.grid()
plt.tight_layout()
plt.savefig("euro2012_goals.png")
plt.show()