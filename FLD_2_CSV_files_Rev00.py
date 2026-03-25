import os
import shutil

source_root = r"D:\1. WRA\Sept_22\Sept_22"
destination = r"D:\1. WRA\Sept_22\Sept_223"

os.makedirs(destination, exist_ok=True)

count = 0

for root, dirs, files in os.walk(source_root):
    for file in files:
        if file.lower().endswith(".csv"):
            source_file = os.path.join(root, file)
            dest_file = os.path.join(destination, file)

            shutil.copy(source_file, dest_file)
            print(f"Copied: {file}")
            count += 1

print(f"\n✅ Done! Total files copied: {count}")