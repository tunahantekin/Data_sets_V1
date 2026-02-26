import pandas as pd

# Dosya yollarını kendine göre düzenle
validated_path = r"C:\Users\Tunahan\Desktop\Deep_fake\cv-corpus-24.0-2025-12-05\tr\validated.tsv"
durations_path = r"C:\Users\Tunahan\Desktop\Deep_fake\cv-corpus-24.0-2025-12-05\tr\clip_durations.tsv"

# TSV dosyalarını yükle
validated = pd.read_csv(validated_path, sep="\t")
durations = pd.read_csv(durations_path, sep="\t")

# Toplam kayıt sayısı
print("Toplam kayıt sayısı:", len(validated))

# Kaç farklı speaker var?
unique_speakers = validated["client_id"].nunique()
print("Toplam farklı speaker sayısı:", unique_speakers)

# Speaker başına kaç kayıt var?
speaker_counts = validated["client_id"].value_counts()

print("\nEn çok kaydı olan ilk 10 speaker:")
print(speaker_counts.head(10))

print("\nEn az kaydı olan ilk 10 speaker:")
print(speaker_counts.tail(10))


# ============================
# 2 saniyeden kısa kayıtları filtreleme
# ============================

# durations dosyasında genelde 'clip' ve 'duration' sütunu olur
# validated içindeki 'path' ile eşleştiriyoruz

# durations ile birleştir
merged = validated.merge(
    durations,
    left_on="path",
    right_on="clip",
    how="inner"
)

# milisaniyeyi saniyeye çevir
merged["duration_sec"] = merged["duration[ms]"] / 1000.0

# 2 saniyeden uzun olanları filtrele
filtered = merged[merged["duration_sec"] >= 2.0]

print("\n2 saniyeden uzun kayıt sayısı:", len(filtered))
print("Filtre sonrası farklı speaker sayısı:", filtered["client_id"].nunique())