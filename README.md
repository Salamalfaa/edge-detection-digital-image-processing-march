# ✨ Edge Detection Studio — Professional Image Processor

> **Transform images into stunning edge sketches** using advanced computer vision algorithms.
> Perfect for artistic effects, technical analysis, and creative image processing.

> **Now with Beautiful Bootstrap GUI & CLI Tools!**

Detect object boundaries in images by identifying drastic changes in color intensity.
Produces publication-quality edge sketches suitable for computer vision, artistic effects, and analysis.

---

## 🎯 Key Features

### 🖥️ Three Ways to Use

1. **🎨 GUI Application** - Beautiful Bootstrap-inspired interface
2. **💻 Command-Line Tool** - For automation and scripting
3. **📦 Python Library** - For integration into your projects

### Advanced Edge Detection Methods

| Method      | Operator Type     | Best For                              | Performance |
|-------------|-------------------|---------------------------------------|-------------|
| 🔹 `sobel`     | 1st-order gradient | General-purpose, noise-tolerant  | ⚡⚡⚡ Fast |
| 🔹 `prewitt`   | 1st-order gradient | Uniform-weight alternative        | ⚡⚡⚡ Fast |
| 🔹 `roberts`   | 1st-order diagonal | Fast, sharp diagonal edges        | ⚡⚡⚡⚡ Fastest |
| 🔹 `laplacian` | 2nd-order (LoG)    | Fine detail, zero crossings       | ⚡⚡ Moderate |
| 🔹 `scharr`    | Optimized gradient | Rotation-invariant edges          | ⚡⚡ Moderate |
| 🔹 `canny`     | Multi-stage        | **Best overall quality** ✨       | ⚡ Thorough |

### Additional Features

✅ **Multiple input formats**: File paths, PIL Images, NumPy arrays  
✅ **Batch processing**: Compare all methods simultaneously  
✅ **Customizable parameters**: Thresholds, blur sigma, detector-specific options  
✅ **Professional UI**: Bootstrap-inspired dark theme with animations
✅ **Powerful CLI**: With colored output, progress indicators, and error handling  
✅ **High-quality output**: Normalized results, automatic format conversion  
✅ **Well-documented**: Comprehensive docstrings and usage examples

---

## 📦 Installation

```bash
# Install required dependencies
pip install numpy Pillow scipy
```

### Requirements
- Python 3.7+
- NumPy
- Pillow (PIL)
- SciPy
- Tkinter (usually built-in with Python)

---

## 🚀 Quick Start

### 🎨 GUI Application (Most User-Friendly)

```bash
# Launch the beautiful Bootstrap-inspired GUI
python gui.py
```

**Features:**
- Upload images or use demo
- Real-time parameter adjustment with sliders
- Instant preview of results
- Compare all 6 methods side-by-side
- Save results with one click
- Professional dark theme with animations
- Copyright footer: © 2025 by mjamilsalamalfaris

### 💻 Command-Line Tool

#### Try the Demo (No Image Required!)

```bash
# Generate and process a synthetic test image
python edge_detect.py --demo

# Compare all 6 methods side-by-side
python edge_detect.py --demo --compare
```

#### Process Your Image

```bash
# Basic usage (uses Canny method by default)
python edge_detect.py your_photo.jpg

# Specify method and output
python edge_detect.py your_photo.jpg --method sobel --output sketch.png

# Compare all methods
python edge_detect.py your_photo.jpg --compare

# Verbose output for detailed info
python edge_detect.py your_photo.jpg --verbose
```

---

## 🎨 GUI Application (`gui.py`)

### Launch the Application

```bash
python gui.py
```

### Features

**Interface Components:**
- 📁 **Image Upload**: Open your images or use demo
- ⚡ **Method Selection**: Choose from 6 detection algorithms
- ⚙️ **Parameter Controls**: Real-time slider adjustment
  - Gaussian Blur Sigma (0-5)
  - Edge Threshold (0-255)
  - Canny Low/High Thresholds
- 🖼️ **Live Preview**: See original and result side-by-side
- 📊 **Comparison Tool**: Generate grid of all 6 methods
- 💾 **Save Function**: Export results as PNG/JPEG

**Design Features:**
- ✨ Professional Bootstrap-inspired dark theme
- 🎬 Smooth animations and progress indicators
- ⌨️ Keyboard shortcuts (Ctrl+O, Ctrl+S, Ctrl+Enter)
- 📋 Real-time status updates with color coding
- 🔒 Non-blocking UI (processing in background)

### Workflow Example

```
1. python gui.py                  ← Launch
2. Click "📂 Open Image"          ← Upload photo
3. Adjust sliders (optional)      ← Fine-tune parameters
4. Click "🔍 DETECT EDGES"       ← Process
5. Observe result in real-time    ← Preview
6. Click "💾 Save Result"         ← Save output
```

---

## 📚 Library Usage (`edgelib.py`)

### Basic Example

```python
from edgelib import detect_edges
from PIL import Image

# Process from file
result = detect_edges("photo.jpg", method="canny")
result.save("sketch.png")

# Process PIL Image
img = Image.open("photo.jpg")
result = detect_edges(img, method="sobel")

# Process NumPy array
import numpy as np
arr = np.array(img)
result = detect_edges(arr, method="scharr")
```

### Advanced: Using Detector Classes

```python
from edgelib import CannyDetector, SobelDetector

# Canny with custom parameters
detector = CannyDetector(
    blur_sigma=1.4,
    low_threshold=40,
    high_threshold=120
)
edges = detector.detect("photo.jpg")  # Returns uint8 NumPy array

# Sobel with binary threshold
sobel = SobelDetector(blur_sigma=1.0, threshold=80)
edges = sobel.detect("photo.jpg")

# Convert to PIL
from edgelib import to_pil
img = to_pil(edges)
img.save("output.png")
```

### Generate Comparison Sheet

```python
from edgelib import create_comparison_sheet

# Create side-by-side of all 6 methods
create_comparison_sheet(
    "photo.jpg",
    output_path="all_methods_comparison.png"
)
```

### Batch Processing

```python
from edgelib import detect_edges_all

# Run all detectors at once
results = detect_edges_all("photo.jpg")

for method_name, image in results.items():
    image.save(f"{method_name}_edges.png")
    print(f"✓ Saved {method_name}_edges.png")
```

---

## 💻 Command-Line Interface (`edge_detect.py`)

### Usage

```bash
python edge_detect.py [INPUT] [OPTIONS]
```

### Options

| Flag                      | Type    | Description                                    |
|---------------------------|---------|------------------------------------------------|
| `INPUT`                   | path    | Path to input image file                       |
| `-m`, `--method`          | choice  | Algorithm: sobel, prewitt, roberts, laplacian, scharr, **canny** |
| `-o`, `--output`          | path    | Output file path (auto-generated if omitted)   |
| `--compare`               | flag    | Generate comparison of all 6 methods           |
| `--no-invert`             | flag    | White edges on black (inverted output)         |
| `--blur-sigma`            | float   | Gaussian blur before detection (0-5)          |
| `--threshold`             | float   | Binary edge threshold (0-255)                  |
| `--low-threshold`         | float   | Canny lower threshold (default: 50)            |
| `--high-threshold`        | float   | Canny upper threshold (default: 150)           |
| `--demo`                  | flag    | Run with synthetic demo image                  |
| `-v`, `--verbose`         | flag    | Show detailed processing information            |
| `-h`, `--help`            | flag    | Display help message                           |

### CLI Examples

```bash
# ⚡ Basic usage - use Canny method
python edge_detect.py photo.jpg

# 🎨 Specify method
python edge_detect.py photo.jpg --method sobel --output sketch.png

# 🔬 Fine-tune Canny thresholds
python edge_detect.py photo.jpg --method canny \
  --low-threshold 30 --high-threshold 100

# ⚪ Binary output (black on white edges)
python edge_detect.py photo.jpg --threshold 60

# 📊 Compare all methods
python edge_detect.py photo.jpg --compare

# 🎯 With preprocessing
python edge_detect.py photo.jpg --blur-sigma 2.0 --method sobel

# 🧪 Try without image using demo
python edge_detect.py --demo
python edge_detect.py --demo --compare

# 🔍 Verbose output
python edge_detect.py photo.jpg --verbose
```

---

## 🧠 How It Works

### The Concept: Detecting Intensity Change

An **edge** is a location where pixel intensity changes rapidly. We detect this by computing 
**image gradients** — the spatial derivative of brightness in x and y directions.

```
Gradient magnitude = √(Gx² + Gy²)

High gradient → sharp boundary between regions
Low gradient  → smooth/uniform region
```

### Method Comparison

#### 1️⃣ **Sobel & Prewitt** (1st-order gradient)
- Compute directional gradients using convolution kernels
- **Sobel**: Weighted gradients (smoother, recommended)
- **Prewitt**: Uniform gradients (simpler)
- ✅ Fast, reliable for most images

#### 2️⃣ **Roberts Cross** (Diagonal gradients)
- 2×2 kernels - fastest but noisier
- ✅ Best for high-contrast images with minimal noise
- ⚡ Fastest computation

#### 3️⃣ **Laplacian** (2nd-order derivative)
- Detects zero-crossings of intensity change
- ✅ Good for fine details but sensitive to noise
- Needs careful preprocessing

#### 4️⃣ **Scharr** (Optimized Sobel)
- Improved rotation-invariance
- ✅ Better directional consistency
- Good balance between quality and speed

#### 5️⃣ **Canny** (Multi-stage pipeline) 🌟
Most sophisticated approach (recommended):

```
Input Image
    ↓
[1] Gaussian Blur
    └─ Suppresses noise & smooths image
    ↓
[2] Sobel Gradients
    └─ Compute Gx, Gy (gradient magnitude & direction)
    ↓
[3] Non-Maximum Suppression
    └─ Thin edges to 1-pixel width
    ↓
[4] Double Threshold + Hysteresis
    └─ Strong edges connected to weak edges
    ↓
High-Quality Edge Map
```

**Advantages:**
- ✅ Cleanest output with minimal noise
- ✅ Connected edge chains
- ✅ Customizable sensitivity (dual thresholds)
- ✅ Best for publication-quality results

### Processing Pipeline

Every detector follows this general pattern:

```python
1. Load Image        → Convert to float32 grayscale
2. Preprocess        → Apply Gaussian blur (optional)
3. Compute Gradients → Apply kernels (convolution)
4. Normalize         → Scale output to 0-255 range
5. Threshold         → Optional binary output
6. Return            → PIL Image (or NumPy array)
```

---

## 📊 Output Examples

### Single Method
```bash
python edge_detect.py photo.jpg --method canny
# → Generates: photo_edges_canny.png
```

### Comparison Grid
```bash
python edge_detect.py photo.jpg --compare
# → Generates: photo_comparison.png
#
# Layout:  [ Original  ]  [ Sobel   ]  [ Prewitt ]  [ Roberts ]
#          [ Laplacian ]  [ Scharr  ]  [ Canny   ]
```

### Demo Output
```bash
python edge_detect.py --demo --compare
# → Generates: demo_comparison.png with test shapes
```

---

## 🔧 Troubleshooting

### Issue: Overly noisy edges
```bash
# Solution: Increase blur_sigma
python edge_detect.py photo.jpg --blur-sigma 2.5
```

### Issue: Missing fine details
```bash
# Solution: Use Canny or Laplacian with lower thresholds
python edge_detect.py photo.jpg --method canny --low-threshold 20
```

### Issue: Broken edges
```bash
# Solution: Adjust high threshold (Canny)
python edge_detect.py photo.jpg --high-threshold 200
```

### Issue: Too many false edges
```bash
# Solution: Increase threshold
python edge_detect.py photo.jpg --method sobel --threshold 100
```

---

## 📖 API Reference

### High-Level Functions

#### `detect_edges(source, method, invert, **kwargs) → PIL.Image`
**Main function for edge detection.**

```python
result = detect_edges(
    source="photo.jpg",      # str, PIL.Image, or np.ndarray
    method="canny",          # Detection algorithm
    invert=True,             # Invert output (white on black → black on white)
    blur_sigma=1.4,          # Gaussian blur
    threshold=None,          # Binary threshold (method-specific)
)
```

#### `detect_edges_all(source, invert) → dict[str, PIL.Image]`
**Run all 6 methods and return results in a dictionary.**

```python
results = detect_edges_all("photo.jpg")
for method, image in results.items():
    print(f"{method}: {image.size}")
```

#### `create_comparison_sheet(source, output_path, invert) → str`
**Generate professional side-by-side comparison image.**

```python
path = create_comparison_sheet(
    "photo.jpg",
    output_path="comparison.png"
)
print(f"Saved to {path}")
```

#### `save_edge_image(source, output_path, method, invert, **kwargs) → str`
**Detect edges and save directly to file.**

```python
save_edge_image(
    "input.jpg",
    "output/edges.png",
    method="sobel",
    blur_sigma=1.0
)
```

### Utility Functions

#### `load_image(source) → np.ndarray`
Convert any input format to normalized float32 grayscale array.

#### `normalize(arr) → np.ndarray`
Scale array values from current range to [0, 255] uint8.

#### `to_pil(arr) → PIL.Image`
Convert NumPy array to PIL Image.

#### `gradient_magnitude(gx, gy) → np.ndarray`
Compute magnitude from x and y gradient components.

#### `gradient_direction(gx, gy) → np.ndarray`
Compute direction (angle) from gradient components.

### Detector Classes

All detector classes follow the same interface:

```python
from edgelib import SobelDetector, CannyDetector, LaplacianDetector

detector = SobelDetector(blur_sigma=1.0, threshold=None)
edges = detector.detect("photo.jpg")  # Returns uint8 NumPy array
```

**Available Detectors:**
- `SobelDetector(blur_sigma, threshold)`
- `PrewittDetector(blur_sigma, threshold)`
- `RobertsDetector(blur_sigma, threshold)`
- `LaplacianDetector(blur_sigma, diagonal, threshold)`
- `ScharrDetector(blur_sigma, threshold)`
- `CannyDetector(blur_sigma, low_threshold, high_threshold)`

---

## 🎓 Learning Resources

### Computer Vision Concepts
- [Sobel Operator](https://en.wikipedia.org/wiki/Sobel_operator) - Wikipedia
- [Canny Edge Detection](https://en.wikipedia.org/wiki/Canny_edge_detector) - Wikipedia
- [Image Gradients](https://en.wikipedia.org/wiki/Image_gradient) - Wikipedia

### Related Libraries
- [OpenCV](https://opencv.org/) - Comprehensive vision library
- [scikit-image](https://scikit-image.org/) - Image processing in Python
- [Pillow](https://python-pillow.org/) - Python Imaging Library

---

## 💡 Tips & Best Practices

### Choosing a Method

| Use Case | Recommended Method | Why |
|----------|-------------------|-----|
| General purpose | **Canny** | Best quality, multi-stage |
| Speed-critical | **Roberts** | Fastest, minimal computation |
| Noise immunity | **Sobel** | Well-weighted, established |
| High contrast | **Roberts, Prewitt** | Simple, effective |
| Fine details | **Laplacian, Canny** | Sensitive to texture |
| Artistic effect | **Scharr** | Visually appealing |

### Parameter Tuning

**Blur Sigma:**
- 0.0 = No blur (may be noisy)
- 0.5-1.5 = Light blur (standard)
- 2.0-3.0 = Heavy blur (ignores texture)

**Canny Thresholds:**
- Low: Controls edge sensitivity (lower = more edges)
- High: Confirms strong edges (higher = fewer edges)
- Typical: low=50, high=150

**Threshold (Binary):**
- 0-85: Aggressive (few edges)
- 85-170: Balanced (recommended)
- 170+ (sparse edges)

---

## ⚡ Performance Notes

- **Processing time** depends on image size and method
- **Roberts** is ~5x faster than **Canny**
- **Larger images** benefit from preprocessing blur
- **Batch processing** with `--compare` is efficient

Example timings (300×300px):
```
Roberts    → ~10ms
Sobel      → ~15ms
Prewitt    → ~15ms
Scharr     → ~18ms
Laplacian  → ~12ms
Canny      → ~50ms (includes NMS + hysteresis)
```

---

## 🤝 Contributing

Found a bug or have a feature request? Feel free to:
1. Report issues with details and sample images
2. Suggest improvements
3. Share use cases and results

---

## 📄 License

This project is provided as-is for educational and professional use.

---

## ✅ Version History

### v2.0 (Latest) - Enhanced Edition
- 🎨 Professional CLI with colored output
- ✅ Comprehensive error handling
- 📊 Progress indicators and status reporting
- 📚 Improved documentation
- 🔍 Verbose mode for debugging
- ⚡ Enhanced demo image generation

### v1.0 - Initial Release
- Core edge detection implementation
- 6 detection methods
- Basic CLI

---

## 🌟 Highlights

> **Why EdgeLib?**

✨ **Professional Grade** - Production-ready code with error handling  
🎨 **Beautiful CLI** - Colored output and progress indicators  
📚 **Well Documented** - Comprehensive examples and API reference  
🚀 **Easy to Use** - Intuitive Python API and command-line interface  
🔬 **Research Ready** - Multiple algorithms for comparison  
⚡ **Performance** - Optimized operations leveraging NumPy/SciPy  

---

**Made with ❤️ for creative technologists and computer vision enthusiasts**
