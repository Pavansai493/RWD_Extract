import os
import zipfile
from pathlib import Path

source_root = Path(r"D:\1. WRA\Sept_22\2023")
destination = Path(r"D:\1. WRA\Sept_22\20233")

destination.mkdir(parents=True, exist_ok=True)

count = 0

for zip_file in source_root.glob("*.zip"):
    print(f"Processing: {zip_file.name}")

    with zipfile.ZipFile(zip_file, 'r') as z:
        for file in z.namelist():
            if file.lower().endswith(".csv"):
                
                # Extract file
                extracted_path = z.extract(file, destination)

                # Rename to avoid overwrite
                new_name = destination / f"{zip_file.stem}.csv"
                os.rename(extracted_path, new_name)

                print(f"Extracted: {new_name.name}")
                count += 1

print(f"\n✅ Done! Total CSV extracted: {count}")