import os
from osgeo import gdal

"""
Batch convert GeoTIFF (.tif) files to JPEG2000 (.jp2) format using GDAL.

- Input folder: contains .tif files
- Output folder: converted .jp2 files will be saved here
- Uses JP2OpenJPEG driver (open-source, no license issues)
"""

# Define input and output directories
input_folder = r"C:\input"
output_folder = r"C:\output"

# Create output directory if it does not exist
if not os.path.exists(output_folder):
    os.makedirs(output_folder)
    print(f"[INFO] Created output folder: {output_folder}")

# Initialize counter
count = 0

# Loop through all files in the input directory
for filename in os.listdir(input_folder):
    if filename.lower().endswith(".tif"):
        input_file = os.path.join(input_folder, filename)
        output_file = os.path.join(
            output_folder,
            filename.replace(".tif", ".jp2")
        )

        print(f"[PROCESSING] Converting: {filename}")

        try:
            # Convert using GDAL Translate
            gdal.Translate(
                output_file,
                input_file,
                format='JP2OpenJPEG'
            )
            count += 1

        except Exception as e:
            print(f"[ERROR] Failed to convert {filename}: {e}")

# Final summary
print(f"\n--- Completed! {count} file(s) successfully converted ---")