import pandas as pd
import os
import shutil

# Doğru pathler
base_path = r"cv-corpus-24.0-2025-12-05\tr"

validated_path = os.path.join(base_path, "validated.tsv")
durations_path = os.path.join(base_path, "clip_durations.tsv")
clips_folder = os.path.join(base_path, "clips")

output_folder = "real_dataset"

# Dosyaları yükle
validated = pd.read_csv(validated_path, sep="\t", low_memory=False)
durations = pd.read_csv(durations_path, sep="\t")

# Merge
merged = validated.merge(
    durations,
    left_on="path",
    right_on="clip",
    how="inner"
)

# Milisaniyeyi saniyeye çevir
merged["duration_sec"] = merged["duration[ms]"] / 1000.0

# 2 saniyeden uzun olanları al
filtered = merged[merged["duration_sec"] >= 2.0]

# Speaker başına kayıt sayısı
speaker_counts = filtered["client_id"].value_counts()

# En çok kaydı olan 200 speaker
top_200_speakers = speaker_counts.head(200).index

final_data = []

for speaker in top_200_speakers:
    speaker_data = filtered[filtered["client_id"] == speaker]
    speaker_data = speaker_data.head(50)  # her speaker’dan 50 kayıt
    final_data.append(speaker_data)

final_df = pd.concat(final_data)

print("Toplam seçilen kayıt:", len(final_df))

# Çıkış klasörü oluştur
os.makedirs(output_folder, exist_ok=True)

# Dosyaları kopyala
for _, row in final_df.iterrows():
    src = os.path.join(clips_folder, row["path"])
    dst = os.path.join(output_folder, row["path"])
    
    if os.path.exists(src):
        shutil.copy(src, dst)

print("REAL dataset oluşturuldu.")