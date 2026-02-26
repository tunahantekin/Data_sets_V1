import os

def get_filenames(folder):
    return set(os.listdir(folder))

train = get_filenames("dataset/train/real")
val = get_filenames("dataset/val/real")
test = get_filenames("dataset/test/real")

print("Train-Val kesişim:", len(train & val))
print("Train-Test kesişim:", len(train & test))
print("Val-Test kesişim:", len(val & test))