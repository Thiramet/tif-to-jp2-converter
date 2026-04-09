# 🛰️ TIF to JP2 Converter (GIS Tool)

A lightweight GDAL-based tool for batch converting GeoTIFF (.tif) to JPEG2000 (.jp2), optimized for use in QGIS and geospatial workflows.

## 🚀 Features
- 🔄 Batch conversion from `.tif` to `.jp2`
- 🗺️ Supports geospatial raster data (e.g., Sentinel-2)
- ⚡ Fast processing using GDAL
- 💻 Cross-platform (Windows, Linux, macOS)
- 📦 Open-source and easy to use

## ⚙️ Requirements
- Python 3.x
- GDAL

## ▶️ Usage (Python Console)

You can run this script directly in a Python environment or within the QGIS Python Console.

### 1. Open QGIS Python Console
- Go to **Plugins → Python Console**

### 2. Set input and output paths
```python
input_folder = "./data/input"
output_folder = "./data/output"
```
### 3. Run the script
```python
```python
import os
from osgeo import gdal

"""
Batch convert GeoTIFF (.tif) files to JPEG2000 (.jp2) format using GDAL.

- Input folder: contains .tif files
- Output folder: converted .jp2 files will be saved here
- Uses JP2OpenJPEG driver (open-source, no license issues)
"""

# Define input and output directories
input_folder = r"./data/input"
output_folder = r"./data/input"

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
```

### 4. Load results in QGIS
- Open the Browser Panel
- Navigate to data/output/
- Drag and drop .jp2 files into the map

## 🗺️ Notes
- Ensure GDAL is properly configured in your QGIS environment.
- Supports satellite imagery such as Sentinel-2 and other raster datasets.
