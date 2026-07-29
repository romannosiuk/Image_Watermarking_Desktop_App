# Image Watermarking Desktop App

A simple and intuitive desktop application for adding text watermarks to images. Built with Python, Tkinter, and Pillow.

## Features

- **Easy Image Loading**: Support for multiple image formats (JPG, JPEG, PNG, WEBP, BMP)
- **Real-time Preview**: See your watermark changes instantly as you adjust settings
- **Customizable Watermarks**:
  - Custom watermark text
  - Multiple font options
  - Adjustable text size (10-500 pixels)
  - Color picker for watermark color
  - Three positioning options: Top left, Center, Bottom right
- **High-Quality Output**: Save watermarked images in JPG or PNG format
- **Responsive UI**: Window resizes smoothly with live preview updates

## Requirements

- Python 3.6+
- tkinter (usually comes with Python)
- Pillow (PIL)

## Installation

1. Clone or download this repository:
```bash
git clone <repository-url>
cd Image_Watermarking_Desktop_App
```

2. Create a virtual environment (optional but recommended):
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. Install required dependencies:
```bash
pip install Pillow
```

## Usage

1. Run the application:
```bash
python main.py
```

2. **Load an image**:
   - Click the "Select image" button
   - Choose an image file from your computer

3. **Configure your watermark**:
   - Enter the watermark text in the "Watermark text" field
   - Select a font from the dropdown menu
   - Adjust the text size using the spinner control
   - Choose a watermark color by clicking "Choose Color..."
   - Select the watermark position (Top left, Center, or Bottom right)

4. **Preview**:
   - The preview updates in real-time as you make changes
   - Resize the window to see the preview at different scales

5. **Save**:
   - Click the "Save" button when satisfied with your watermark
   - Choose a location and format (JPG or PNG)
   - The image will be saved with your watermark applied

## Interface Overview

- **Left Panel**: Controls for watermark customization
  - Image selection button
  - Watermark settings (text, color, font, size, position)
  - Save button

- **Right Panel**: Live preview of the watermarked image

## Default Settings

- Default text: Empty
- Default color: White
- Default font: Arial (or first available system font)
- Default size: 40 pixels
- Default position: Top left

## Technical Details

- **GUI Framework**: Tkinter (Python's standard GUI library)
- **Image Processing**: Pillow (PIL)
- **Architecture**: Single-file application for easy deployment

## Supported Image Formats

**Input**: JPG, JPEG, PNG, WEBP, BMP, and other formats supported by Pillow
**Output**: JPG, PNG

## Troubleshooting

- **Font not found**: If the selected font is not available on your system, the app automatically falls back to Arial or the default system font
- **Image won't load**: Ensure the file is a valid image format
- **Preview not updating**: Try resizing the window to trigger an update

## License

This project is provided as-is for personal and educational use.

## Author

Created as a portfolio project demonstrating Python desktop application development with Tkinter and image processing capabilities.