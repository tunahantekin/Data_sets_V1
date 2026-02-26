import pandas as pd
import os
import shutil
import random

# Ana path
base_path = r"cv-corpus-24.0-2025-12-05\tr"

validated_path = os.path.join(base_path, "validated.tsv")
durations_path = os.path.join(base_path, "clip_durations.tsv")
clips_folder = os.path.join(base_path, "clips")

# Dataset klasörü
output_base = "dataset"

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

# 2 saniye filtresi
merged["duration_sec"] = merged["duration[ms]"] / 1000.0
filtered = merged[merged["duration_sec"] >= 2.0]

# Speaker başına kayıt
speaker_counts = filtered["client_id"].value_counts()

# En çok kaydı olan 200 speaker
top_200 = list(speaker_counts.head(200).index)

# Karıştır
random.shuffle(top_200)

train_speakers = top_200[:140]
val_speakers = top_200[140:170]
test_speakers = top_200[170:200]

# Klasörleri oluştur
for split in ["train", "val", "test"]:
    os.makedirs(os.path.join(output_base, split, "real"), exist_ok=True)

def copy_files(speaker_list, split_name):
    for speaker in speaker_list:
        speaker_data = filtered[filtered["client_id"] == speaker].head(50)
        for _, row in speaker_data.iterrows():
            src = os.path.join(clips_folder, row["path"])
            dst = os.path.join(output_base, split_name, "real", row["path"])
            if os.path.exists(src):
                shutil.copy(src, dst)

copy_files(train_speakers, "train")
copy_files(val_speakers, "val")
copy_files(test_speakers, "test")

print("Train/Val/Test REAL split tamamlandı.")