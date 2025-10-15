# App Store Screenshots Generator

This Python script automatically resizes images for App Store screenshots while maintaining their aspect ratio and centering them on a black background.

## Prerequisites

- Python 3.x
- Pillow (PIL Fork)

## Installation

1. Clone this repository or download the files
2. Install dependencies:

```bash
pip install Pillow
```

## Directory Structure

```
.
├── original-files/     # Directory containing original images
├── output-files/      # Directory where resized images will be saved
└── generate-appstore-screenshots.py
```

## Usage

The script accepts the following parameters:

- `--width` : Target width in pixels (required)
- `--height` : Target height in pixels (required)
- `--input-dir` : Directory containing images to process (optional, default: "original-files")

### Example Command

```bash
python generate-appstore-screenshots.py --width 2064 --height 2752
```

### Example with Custom Input Directory

```bash
python generate-appstore-screenshots.py --width 2064 --height 2752 --input-dir "my-images"
```

## How It Works

1. The script reads all images (PNG, JPG, JPEG) from the input directory
2. For each image:
   - Calculates the ratio to maintain aspect ratio
   - Resizes the image while preserving proportions
   - Centers the image on a black background with specified dimensions
   - Saves the image to the output directory

## Output Format

Resized images are saved in the `output-files/{width}x{height}/` directory with the same filename as the original.

## App Store Dimensions Reference

- iPhone 6.7" Display (iPhone 14 Pro Max) : 1290 x 2796
- iPhone 6.5" Display (iPhone 14 Plus) : 1290 x 2796
- iPhone 5.5" Display : 1242 x 2208
- iPad Pro 12.9" Display : 2048 x 2732
- iPad Pro 11" Display : 1668 x 2388
- iPad Pro 10.5" Display : 1668 x 2224
- iPad Air 10.9" Display : 1640 x 2360
- iPad 10.2" Display : 1620 x 2160
- iPad mini 8.3" Display : 1488 x 2266
