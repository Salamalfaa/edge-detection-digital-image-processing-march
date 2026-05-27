# 📚 Panduan Lengkap Edge Detection Studio - Bahasa Indonesia

> **Panduan Komprehensif untuk Memahami dan Menggunakan Aplikasi Edge Detection Studio**

**Dibuat oleh:** mjamilsalamalfaris  
**Tanggal:** 10 Maret 2026  
**Versi:** 2.0 - Edisi Profesional dengan GUI Bootstrap

---

## 📖 Daftar Isi

1. [Pengenalan Proyek](#pengenalan-proyek)
2. [Instalasi & Setup](#instalasi--setup)
3. [Memulai Cepat](#memulai-cepat)
4. [Cara Kerja Program](#cara-kerja-program)
5. [Panduan Penggunaan GUI](#panduan-penggunaan-gui)
6. [Penggunaan CLI](#penggunaan-cli)
7. [Penggunaan Library Python](#penggunaan-library-python)
8. [Perbandingan Metode](#perbandingan-metode)
9. [Troubleshooting](#troubleshooting)
10. [Tips & Trik](#tips--trik)

---

## Pengenalan Proyek

### ✨ Apa Itu Edge Detection?

**Edge Detection (Deteksi Tepi)** adalah teknik dalam pengolahan citra digital yang mendeteksi perubahan intensitas warna yang tajam dalam gambar. Aplikasi ini mengubah foto biasa menjadi sketsa bergaris yang menakjubkan.

```
Foto Asli              Hasil Edge Detection
┌─────────────┐        ┌─────────────┐
│  Gambar     │   -->  │  Garis Tepi │
│   Normal    │        │   Putih     │
└─────────────┘        └─────────────┘
```

### 🎯 Tujuan Proyek

Proyek ini menyediakan **tools profesional** untuk deteksi tepi gambar dengan:
- 6 algoritma modern (Sobel, Prewitt, Roberts, Laplacian, Scharr, Canny)
- Interface GUI yang indah dan user-friendly
- Command-line tools untuk automation
- Library Python untuk integrasi ke project lain

### 📦 Komponen Proyek

```
📁 PCD-Tugas/
├── 📄 edge_detect.py          ← CLI Application (Command-line)
├── 📄 edgelib.py              ← Library Inti (Core Library)
├── 📄 gui.py                  ← GUI Application (Interface Grafis)
├── 📄 README.md               ← Dokumentasi Teknis
├── 📄 SETUP_GUIDE.md          ← Panduan Setup
├── 📄 IMPROVEMENTS.md         ← Daftar Perubahan
└── 📄 PANDUAN_LENGKAP_INDONESIA.md  ← File Ini
```

---

## Instalasi & Setup

### ✅ Langkah 1: Persiapan

**Sistem Operasi yang Didukung:**
- Windows 10/11
- macOS 10.14+
- Linux (Ubuntu, Debian, etc)

**Persyaratan:**
- Python 3.7 atau lebih baru
- pip (Python package manager)

**Verifikasi Python:**
```bash
python --version  # Seharusnya menampilkan Python 3.7+
```

### ✅ Langkah 2: Download/Clone Project

```bash
# Jika menggunakan git
git clone <repository-url>
cd PCD-Tugas

# Atau copy folder project ke komputer Anda
```

### ✅ Langkah 3: Buat Virtual Environment (Opsional tapi Direkomendasikan)

```bash
# Buat virtual environment
python -m venv .venv

# Aktivasi virtual environment
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
```

### ✅ Langkah 4: Install Dependensi

```bash
# Install library yang diperlukan
pip install numpy Pillow scipy

# Atau menggunakan requirements.txt jika tersedia
pip install -r requirements.txt
```

**Penjelasan Library:**
- **NumPy** - Komputasi numerik dan manipulasi array
- **Pillow** - Pemrosesan dan manipulasi gambar
- **SciPy** - Operasi scientific computing (convolution, filters)

### ✅ Langkah 5: Verifikasi Instalasi

```bash
# Test import library
python -c "import numpy, PIL, scipy; print('✓ Semua library terinstall!')"

# Test edge detection
python edge_detect.py --demo
```

Jika tidak ada error, instalasi berhasil! ✅

---

## Memulai Cepat

### 🚀 Opsi 1: GUI Aplikasi (Paling Mudah)

```bash
# Jalankan aplikasi dengan interface grafis
python gui.py
```

**Apa yang akan terjadi:**
1. Jendela aplikasi terbuka
2. Anda bisa upload gambar atau gunakan demo
3. Pilih metode deteksi edge
4. Klik "DETECT EDGES"
5. Hasil muncul di panel kanan

### 🚀 Opsi 2: Command Line (Untuk Batch)

```bash
# Gunakan gambar demo (tidak perlu foto)
python edge_detect.py --demo

# Gunakan foto Anda sendiri
python edge_detect.py photo.jpg

# Ubah metode (bukan Canny)
python edge_detect.py photo.jpg --method sobel

# Bandingkan semua 6 metode
python edge_detect.py photo.jpg --compare
```

### 🚀 Opsi 3: Library Python (Untuk Developer)

```python
from edgelib import detect_edges

# Deteksi tepi dengan Canny
result = detect_edges("photo.jpg", method="canny")
result.save("hasil_edges.png")

# Coba metode lain
result = detect_edges("photo.jpg", method="sobel")
result.save("hasil_sobel.png")
```

---

## Cara Kerja Program

### 🧠 Konsep Dasar: Apa Itu Edge?

**Edge (Tepi)** adalah garis di mana ada perubahan besar dalam warna/intensitas gambar.

```
Gambar Smooth      Gambar dengan Edge
│░░░░████│       │░░░░██░░░░│
│░░░░████│  -->  │░░░░██░░░░│  <-- Ada perbedaan
│░░░░████│       │░░░░██░░░░│
       ^
   Tepi di sini (intensitas berubah drastis)
```

### 📊 Bagaimana Deteksi Tepi Bekerja?

#### Proses Umum (Pipeline)

```
Input Image
    ↓
[1] Load & Convert ke Grayscale
    └─ Ubah warna RGB menjadi hitam-putih
    ↓
[2] Gaussian Blur (Optional)
    └─ Hapus noise, buat lebih smooth
    ↓
[3] Compute Gradients
    └─ Hitung perubahan intensitas di x dan y
    ↓
[4] Calculate Magnitude
    └─ Berapa besar perubahan intensitasnya?
    ↓
[5] Normalize & Threshold
    └─ Ubah ke range 0-255, buat biner
    ↓
Output: Edge Map
    └─ Gambar garis putih di background hitam
```

### 🔬 Penjelasan Setiap Langkah

#### Langkah 1: Grayscale Conversion
```
RGB: (254, 0, 0) - Merah
           ↓
Grayscale: 76 - Abu-abu gelap

Formula: Y = 0.299*R + 0.587*G + 0.114*B
```

**Mengapa?** Edge detection bekerja pada single channel (grayscale) lebih efisien.

#### Langkah 2: Gaussian Blur
```
Original Image + Noise:
┌─────────┐
│ ░░░░░░░ │  Banyak noise (titik kecil)
│ ░░░░░░░ │
└─────────┘
        ↓ Gaussian Blur
Blurred Image (Smooth):
┌─────────┐
│ ░░░░░░░ │  Lebih smooth, noise berkurang
│ ░░░░░░░ │
└─────────┘
```

**Parameter:** blur_sigma (0-5)
- 0 = Tanpa blur
- 1-1.5 = Standard (recommended)
- 2-3 = Heavy, lebih artistic

#### Langkah 3: Compute Gradients

Gradien adalah **turunan** (rate of change) intensitas gambar.

```
Gambar:      Gradien X:    Gradien Y:
[100 200]    [100 0]       [0 0]
[100 200]    [100 0]       [100 100]
             └─ Perubahan  └─ Perubahan
              di arah X     di arah Y
```

**Metode Gradient:**

1. **Sobel Operator** (3×3 kernel)
```
    [-1  0  +1]         [-1  -2  -1]
Gx= [-2  0  +2]    Gy=  [ 0   0   0]
    [-1  0  +1]         [+1  +2  +1]
```

2. **Roberts Cross** (2×2 kernel, paling cepat)
```
    [+1   0]         [ 0  +1]
Gx= [ 0  -1]    Gy= [-1   0]
```

#### Langkah 4: Calculate Magnitude

Setelah mendapat Gx dan Gy, hitung besarnya:

```
Magnitude = √(Gx² + Gy²)

Contoh:
Gx = 3, Gy = 4
Magnitude = √(9 + 16) = √25 = 5

Nilai tinggi = Ada edge besar
Nilai rendah = Area smooth
```

#### Langkah 5: Normalize & Threshold

```
Raw magnitude: 0-255 bisa
Normalized:    0-255 pasti
Threshold:     0 atau 255 (binary)
              (hitam atau putih)
```

### 🎯 Perbandingan 6 Metode Deteksi

#### 1. **Sobel** - Sobel Operator
```
Kecepatan      : ⚡⚡⚡ Cepat
Kualitas       : ⭐⭐⭐⭐ Baik
Noise Immunity : ⭐⭐⭐⭐ Baik
Waktu (300px)  : ~15ms

Kelebihan:
✓ Balanced (cepat dan berkualitas)
✓ Weighted gradient (lebih smooth)
✓ Robust terhadap noise

Kekurangan:
✗ Garis bisa tebal
✗ Butuh tuning parameter

Gunakan untuk: General purpose
```

#### 2. **Prewitt** - Uniform Gradient
```
Kecepatan      : ⚡⚡⚡ Cepat
Kualitas       : ⭐⭐⭐ Cukup
Noise Immunity : ⭐⭐⭐ Cukup
Waktu (300px)  : ~15ms

Kelebihan:
✓ Mudah dipahami (uniform weighting)
✓ Cepat
✓ Alternative untuk Sobel

Kekurangan:
✗ Sedikit lebih noisy dari Sobel

Gunakan untuk: Alternative ke Sobel
```

#### 3. **Roberts** - Diagonal Gradient
```
Kecepatan      : ⚡⚡⚡⚡ TERCEPAT
Kualitas       : ⭐⭐ Cukup
Noise Immunity : ⭐⭐ Kurang
Waktu (300px)  : ~10ms

Kelebihan:
✓ TERCEPAT (~5x dari Canny)
✓ Kernel kecil (2×2)
✓ Detail diagonal bagus

Kekurangan:
✗ Sensitif noise
✗ Butuh preprocessing blur

Gunakan untuk: High-contrast, speed-critical
```

#### 4. **Laplacian** - 2nd Order Derivative
```
Kecepatan      : ⚡⚡ Moderate
Kualitas       : ⭐⭐⭐ Cukup (fine detail)
Noise Immunity : ⭐⭐ Sensitif noise
Waktu (300px)  : ~12ms

Kelebihan:
✓ Deteksi detail halus
✓ Zero-crossing detection
✓ Bagus untuk texture

Kekurangan:
✗ Sangat sensitif noise
✗ Perlu blur signifikan

Gunakan untuk: Fine details, texture analysis
```

#### 5. **Scharr** - Optimized Sobel
```
Kecepatan      : ⚡⚡ Moderate
Kualitas       : ⭐⭐⭐⭐ Baik (rotation-inv)
Noise Immunity : ⭐⭐⭐⭐ Baik
Waktu (300px)  : ~18ms

Kelebihan:
✓ Rotation-invariant (consistent all angles)
✓ Visually appealing
✓ Better directional consistency

Kekurangan:
✗ Sedikit lebih lambat dari Sobel

Gunakan untuk: Professional results, artistic
```

#### 6. **Canny** - Multi-Stage Pipeline ⭐
```
Kecepatan      : ⚡ Moderate
Kualitas       : ⭐⭐⭐⭐⭐ TERBAIK
Noise Immunity : ⭐⭐⭐⭐⭐ TERBAIK
Waktu (300px)  : ~50ms

Pipeline:
1. Gaussian Blur
2. Sobel gradients
3. Non-maximum suppression (thin edges)
4. Double threshold + hysteresis (connect edges)

Kelebihan:
✓ Hasil TERBAIK kualitas
✓ Output terthin dan terclean
✓ Connected edge chains
✓ Customizable (low/high threshold)

Kekurangan:
✗ Paling lambat (~5x dari Roberts)
✗ Lebih kompleks

Gunakan untuk: RECOMMENDED, publication quality
```

### 📊 Tabel Perbandingan Cepat

| Aspek | Sobel | Prewitt | Roberts | Laplacian | Scharr | Canny |
|-------|-------|---------|---------|-----------|--------|-------|
| Kecepatan | ⚡⚡⚡ | ⚡⚡⚡ | ⚡⚡⚡⚡ | ⚡⚡ | ⚡⚡ | ⚡ |
| Kualitas | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| Rekomendasi | ✓ | - | Cepat | Detail | Artistic | ✓ BEST |

---

## Panduan Penggunaan GUI

### 🎨 Membuka Aplikasi GUI

```bash
python gui.py
```

**Jendela akan terbuka dengan layout profesional Bootstrap.**

### 🖥️ Struktur Interface

Aplikasi terbagi menjadi 3 bagian utama:

```
┌────────────────────────────────────────────────────────┐
│  🎨 Edge Detection Studio                              │
│  Professional Image Processing with Advanced Algorithms│
└────────────────────────────────────────────────────────┘
        ↓
┌────────────────────────────────────────────────────────┐
│  LEFT PANEL          │        RIGHT PANEL              │
│  (Control Panel)     │        (Preview)                │
│                      │                                 │
│  ├─ 📁 Image File   │  ├─ 📷 Original Image          │
│  ├─ ⚡ Method       │  ├─ ✨ Result Image            │
│  ├─ ⚙️ Parameters   │  │                              │
│  ├─ 🚀 Process       │  │                              │
│  └─ Status           │  │                              │
│                      │                                 │
└────────────────────────────────────────────────────────┘
        ↓
┌────────────────────────────────────────────────────────┐
│  © 2025 by mjamilsalamalfaris                          │
└────────────────────────────────────────────────────────┘
```

### 📋 Panel Kiri - Control Panel

#### 📁 Bagian: Image File

```
┌─────────────────────────┐
│ 📁 IMAGE FILE           │
├─────────────────────────┤
│ [📂 Open Image]         │  ← Upload gambar dari komputer
│ [🎨 Demo Image]         │  ← Gunakan gambar demo
│                         │
│ 📄 No image loaded      │  ← Status gambar
└─────────────────────────┘
```

**Langkah:**
1. Klik "📂 Open Image" untuk upload gambar
2. Atau klik "🎨 Demo Image" untuk coba dengan contoh
3. Gambar akan muncul di panel kanan

#### ⚡ Bagian: Detection Method

```
┌─────────────────────────────────┐
│ ⚡ DETECTION METHOD             │
├─────────────────────────────────┤
│ [Dropdown: canny   ] ▼         │
│  ├─ canny (selected)            │
│  ├─ sobel                       │
│  ├─ prewitt                     │
│  ├─ roberts                     │
│  ├─ laplacian                   │
│  └─ scharr                      │
└─────────────────────────────────┘
```

**Cara Pilih:**
1. Klik dropdown
2. Pilih metode yang diinginkan
3. Rekomendasi: Gunakan `canny` untuk hasil terbaik

#### ⚙️ Bagian: Advanced Parameters

```
┌──────────────────────────────────────┐
│ ⚙️  ADVANCED PARAMETERS              │
├──────────────────────────────────────┤
│ Gaussian Blur          [Slider 1.0]  │
│ ▓░░░░░░░░░░░░░░░░░░░░               │
│ 0          2.5         5             │
│                                      │
│ Edge Threshold         [Slider Auto] │
│ ░░░░░░░░░░░░░░░░░░░░░░              │
│ 0          127.5       255           │
│                                      │
│ Canny Low Threshold    [Slider 50]   │
│ ░░░░░░░░░░░░░░░░░░░░░░              │
│ 0          127.5       255           │
│                                      │
│ Canny High Threshold   [Slider 150]  │
│ ░░░░░░░░░░░░░░░░░░░░░░              │
│ 0          127.5       255           │
└──────────────────────────────────────┘
```

**Parameter Explanation:**

1. **Gaussian Blur** (0-5)
   - Nilai: Seberapa banyak blur
   - Rendah (0.5-1): Keep detail
   - Tinggi (2-3): Smooth, artistic

2. **Edge Threshold** (0-255)
   - Untuk method non-Canny
   - Nilai: Sensitivitas deteksi
   - Rendah: Lebih banyak edge
   - Tinggi: Lebih sedikit edge

3. **Canny Low/High Threshold**
   - Hanya untuk method Canny
   - Low: Minimal confidence
   - High: Maximal confidence
   - Contoh: Low=30, High=100 (lebih aggressive)

#### 🔄 Opsi: Invert Colors

```
☐ 🔄 Invert Colors (White edges)
```

- ✓ Checked: Tepi putih di background hitam (recommended)
- ☐ Unchecked: Tepi hitam di background putih

#### 🚀 Bagian: Process

```
┌──────────────────────────────────┐
│ 🚀 PROCESS                       │
├──────────────────────────────────┤
│ [🔍 DETECT EDGES]               │  ← Tombol utama
│ [████████░░░░░░░░░] Progress    │  ← Loading bar
│ [📊 Compare Methods]             │  ← Compare semua
│ [💾 Save Result]                │  ← Simpan hasil
│                                  │
│ ✓ Status Label                   │
└──────────────────────────────────┘
```

**Warna Status:**
- 🟢 **Green** - Sukses/Ready
- 🟡 **Yellow** - Sedang processing
- 🔴 **Red** - Error

### 🖼️ Panel Kanan - Preview

```
┌─────────────────────────────────┬─────────────────────────────────┐
│ 📷 ORIGINAL IMAGE               │ ✨ RESULT                      │
│ Input                           │ Method: CANNY                   │
├─────────────────────────────────┼─────────────────────────────────┤
│                                 │                                 │
│        [Foto Asli]              │        [Hasil Edge]             │
│                                 │                                 │
│        350×450px                │        350×450px                │
│                                 │                                 │
│                                 │                                 │
└─────────────────────────────────┴─────────────────────────────────┘
```

### 📝 Step-by-Step: Menggunakan GUI

#### Scenario 1: Menggunakan Gambar Sendiri

```
STEP 1: Buka GUI
$ python gui.py
└─ Jendela aplikasi terbuka

STEP 2: Upload Gambar
├─ Klik tombol "📂 Open Image"
├─ Pilih file .jpg, .png, atau format lain
└─ Gambar muncul di panel kiri "📷 ORIGINAL IMAGE"

STEP 3: Pilih Metode (Optional - Default: Canny)
├─ Klik dropdown "⚡ DETECTION METHOD"
├─ Pilih: sobel, prewitt, roberts, laplacian, scharr, atau canny
└─ Canny (default) RECOMMENDED

STEP 4: Atur Parameter (Optional)
├─ Blur Sigma: Geser slider (1.0 recommended)
├─ Threshold: Sesuaikan untuk effect
├─ Canny thresholds: Jika pakai Canny
└─ Invert: Centang untuk tepi putih

STEP 5: Proses
├─ Klik tombol "🔍 DETECT EDGES"
├─ Tunggu progress bar selesai
├─ Status berubah dari 🟡 Yellow ke 🟢 Green
└─ Hasil muncul di panel kanan "✨ RESULT"

STEP 6: Simpan Hasil
├─ Klik tombol "💾 Save Result"
├─ Pilih lokasi dan nama file
└─ File tersimpan (default: edge_[method].png)
```

#### Scenario 2: Mencoba Metode Lain

```
STEP 1: Gambar sudah terbuka dari Scenario 1

STEP 2: Ubah Metode
├─ Dropdown: Pilih "sobel"
└─ Klik "🔍 DETECT EDGES"

STEP 3: Bandingkan Hasil
├─ Lihat perbedaan di panel result
├─ Sobel mungkin lebih detail/noisy dibanding Canny
└─ Lepas/Copy hasil untuk perbandingan

STEP 4: Coba Metode Lain
├─ Ulangi STEP 2 untuk: prewitt, roberts, laplacian, scharr
└─ Bandingkan hasil setiap metode

REKOMENDASI TESTING:
1. Canny ← TERBAIK
2. Sobel ← General purpose
3. Roberts ← Tercepat
4. Scharr ← Artistic
5. Prewitt ← Alternative Sobel
6. Laplacian ← Fine details
```

#### Scenario 3: Compare All Methods

```
STEP 1: Upload gambar
├─ Klik "📂 Open Image"
└─ Pilih gambar

STEP 2: Compare Semua
├─ Klik tombol "📊 Compare All Methods"
├─ Tunggu proses (lebih lama dari single method)
├─ Status: "⏳ Comparing..." → "✓ Complete"
└─ File "comparison.png" terbuat otomatis

STEP 3: Lihat Hasil
├─ Buka file "comparison.png"
├─ Akan melihat grid 4 kolom:
│  ├─ Original, Sobel, Prewitt, Roberts
│  ├─ Laplacian, Scharr, Canny
│  └─ Label di bawah setiap image
└─ Bandingkan visually
```

### ⌨️ Keyboard Shortcuts

```
Ctrl + O  →  Open Image (📂)
Ctrl + S  →  Save Result (💾)
Ctrl + Ent →  Detect Edges (🔍)
```

---

## Penggunaan CLI

### 📍 Command Line Interface

#### Format Umum

```bash
python edge_detect.py [GAMBAR] [OPTIONS]
```

#### Contoh-Contoh Penggunaan

##### 1. Penggunaan Dasar (Canny Default)

```bash
python edge_detect.py photo.jpg
```

**Output:**
```
────────────────────────────────────────────────────────────
📂  Loading Image
  ➜ File: photo.jpg (12,345 bytes, 800×600px)
⚡  Detecting Edges
  Method: CANNY
  ➜ Options: invert=True
  Processing... ✓
💾  Saving Output
✓  SUCCESS → photo_edges_canny.png
  ➜ Dimensions: 800×600px | Size: 45,678 bytes | Time: 0.26s
────────────────────────────────────────────────────────────
```

##### 2. Ubah Metode

```bash
# Sobel method
python edge_detect.py photo.jpg --method sobel

# Roberts (tercepat)
python edge_detect.py photo.jpg --method roberts

# Canny dengan custom thresholds
python edge_detect.py photo.jpg --method canny --low-threshold 30 --high-threshold 100
```

##### 3. Custom Output Path

```bash
python edge_detect.py photo.jpg --output hasil/sketch.png
```

##### 4. Tambah Blur (Pre-processing)

```bash
# Light blur
python edge_detect.py photo.jpg --blur-sigma 1.0

# Heavy blur (smooth, artistic)
python edge_detect.py photo.jpg --blur-sigma 2.5
```

##### 5. Binary Threshold (Non-Canny)

```bash
# High threshold = sedikit edge
python edge_detect.py photo.jpg --method sobel --threshold 100

# Low threshold = banyak edge
python edge_detect.py photo.jpg --method sobel --threshold 50
```

##### 6. Compare All Methods

```bash
python edge_detect.py photo.jpg --compare
```

**Output:**
- File `photo_comparison.png` dengan grid semua 6 metode

##### 7. Invert Colors

```bash
# Tepi hitam di background putih (kebalikan)
python edge_detect.py photo.jpg --no-invert
```

##### 8. Verbose Mode (Debug Info)

```bash
python edge_detect.py photo.jpg --verbose
```

**Output Detail:**
```
  ➜ File: photo.jpg (12,345 bytes, 800×600px)
  ➜ Options: invert=True
  ➜ Parameters: {'low_threshold': 50, 'high_threshold': 150}
  ➜ Dimensions: 800×600px | Size: 45,678 bytes | Time: 0.26s
```

##### 9. Demo Mode (Tanpa Gambar)

```bash
# Generate synthetic test image
python edge_detect.py --demo

# Compare semua dengan demo
python edge_detect.py --demo --compare
```

### 📊 Tabel Semua Options

| Option | Tipe | Default | Keterangan |
|--------|------|---------|-----------|
| `INPUT` | path | - | Path ke gambar |
| `--method, -m` | choice | canny | sobel\|prewitt\|roberts\|laplacian\|scharr\|canny |
| `--output, -o` | path | auto | Path output (auto-gen jika tidak ada) |
| `--compare` | flag | off | Generate comparison semua metode |
| `--blur-sigma` | float | - | Gaussian blur (0-5) |
| `--threshold` | float | - | Binary threshold (0-255) |
| `--low-threshold` | float | 50 | Canny low threshold |
| `--high-threshold` | float | 150 | Canny high threshold |
| `--no-invert` | flag | off | Jangan invert (tepi hitam) |
| `--demo` | flag | off | Gunakan synthetic image |
| `--verbose, -v` | flag | off | Show detail info |
| `--help, -h` | flag | - | Show help |

---

## Penggunaan Library Python

### 📦 Import & Setup

```python
from edgelib import detect_edges, detect_edges_all, create_comparison_sheet
from PIL import Image
import numpy as np
```

### 🎯 Penggunaan Sederhana

#### 1. Dari File Path

```python
result = detect_edges("photo.jpg", method="canny")
result.save("output.png")
```

#### 2. Dari PIL Image

```python
img = Image.open("photo.jpg")
result = detect_edges(img, method="sobel")
result.save("output.png")
```

#### 3. Dari NumPy Array

```python
import numpy as np
arr = np.array(Image.open("photo.jpg"))
result = detect_edges(arr, method="prewitt")
```

### 🔧 Advanced: Custom Parameters

```python
# Sobel dengan custom blur dan threshold
result = detect_edges(
    "photo.jpg",
    method="sobel",
    blur_sigma=1.5,
    threshold=80,
    invert=True
)
result.save("sobel_custom.png")

# Canny dengan custom thresholds
result = detect_edges(
    "photo.jpg",
    method="canny",
    low_threshold=40,
    high_threshold=120,
    blur_sigma=1.4
)
result.save("canny_custom.png")
```

### 📊 Batch Processing: Semua Metode

```python
# Jalankan semua detector sekaligus
results = detect_edges_all("photo.jpg", invert=True)

# Simpan semua hasil
for method_name, image in results.items():
    output_path = f"result_{method_name}.png"
    image.save(output_path)
    print(f"✓ Saved: {output_path}")
```

### 🎨 Generate Comparison Sheet

```python
# Buat grid perbandingan semua metode
path = create_comparison_sheet(
    source="photo.jpg",
    output_path="comparison.png",
    invert=True
)
print(f"✓ Comparison saved: {path}")
```

### 🏗️ Menggunakan Detector Classes

```python
from edgelib import SobelDetector, CannyDetector, RobertsDetector

# Sobel detector dengan parameter custom
sobel = SobelDetector(blur_sigma=1.0, threshold=80)
edges = sobel.detect("photo.jpg")  # Returns numpy array

# Canny dengan dual thresholds
canny = CannyDetector(
    blur_sigma=1.4,
    low_threshold=40,
    high_threshold=120
)
edges = canny.detect("photo.jpg")

# Convert numpy array ke PIL Image
from edgelib import to_pil
image = to_pil(edges)
image.save("output.png")
```

### 🔍 Utility Functions

```python
from edgelib import load_image, normalize, gradient_magnitude, gradient_direction

# Load image (supports: file, PIL Image, numpy array)
gray_array = load_image("photo.jpg")  # Returns: numpy float32

# Normalize ke 0-255
normalized = normalize(gray_array)  # Returns: numpy uint8

# Calculate gradient components manually
import numpy as np
from scipy.ndimage import convolve
gx = convolve(gray_array, sobel_kernel_x)
gy = convolve(gray_array, sobel_kernel_y)

# Get magnitude and direction
mag = gradient_magnitude(gx, gy)
angle = gradient_direction(gx, gy)
```

---

## Perbandingan Metode

### 📊 Tabel Perbandingan Lengkap

```
┌──────────────┬──────┬────────┬──────┬────────┬────────┬────────┐
│ Aspek        │Sobel │Prewitt │Roberts│Laplacian│Scharr │Canny  │
├──────────────┼──────┼────────┼──────┼────────┼────────┼────────┤
│Kecepatan     │⚡⚡⚡ │ ⚡⚡⚡  │⚡⚡⚡⚡│   ⚡⚡  │  ⚡⚡   │   ⚡   │
│Kualitas      │⭐⭐⭐⭐│⭐⭐⭐  │⭐⭐  │⭐⭐⭐ │⭐⭐⭐⭐ │⭐⭐⭐⭐⭐│
│Noise Robust  │⭐⭐⭐⭐│⭐⭐⭐  │⭐⭐  │⭐⭐   │⭐⭐⭐⭐ │⭐⭐⭐⭐⭐│
│Waktu 300px   │ ~15ms│ ~15ms  │ ~10ms│ ~12ms  │ ~18ms  │ ~50ms  │
│Best For      │General│Alt    │Speed │Detail │Artistic│BEST   │
└──────────────┴──────┴────────┴──────┴────────┴────────┴────────┘
```

### 🎯 Rekomendasi Penggunaan

#### Ketika Memilih Metode:

```
Butuh KUALITAS TERBAIK?
└─ Gunakan CANNY ✓ (rekomendasi)

Butuh CEPAT?
├─ Kecepatan kritis → ROBERTS
└─ Balanced → SOBEL

Butuh ARTISTIC EFFECT?
└─ Gunakan SCHARR

Butuh FINE DETAILS?
└─ Gunakan LAPLACIAN (perlu blur tinggi)

General Purpose / Tidak Tahu?
└─ Gunakan CANNY (default, best quality)
```

### 📈 Performance Comparison

```
Grafik Kecepatan (300×300px):
Roberts     ██████████ 1.0x (paling cepat)
Laplacian   ███████████░ 1.2x
Sobel       ███████████░ 1.5x
Prewitt     ███████████░ 1.5x
Scharr      ████████████░ 1.8x
Canny       ██████████████████░ 5.0x

Grafik Kualitas Output:
Sobel       ████████░░ 80%
Prewitt     ███████░░░ 70%
Roberts     ██░░░░░░░░ 20%
Laplacian   ███░░░░░░░ 30%
Scharr      █████████░ 90%
Canny       ██████████ 100% ← BEST
```

---

## Troubleshooting

### ❌ Masalah & ✅ Solusi

### 1. Error: "No module named 'PIL'" atau "No module named 'numpy'"

**Gejala:**
```
ModuleNotFoundError: No module named 'numpy'
```

**Penyebab:** Library belum terinstall

**Solusi:**
```bash
# Install library yang diperlukan
pip install numpy Pillow scipy

# Atau
pip install -r requirements.txt
```

---

### 2. Hasil Edge Terlalu Noisy (Banyak Noise)

**Gejala:** Gambar hasil penuh dengan titik-titik kecil random

**Penyebab:** Input image terlalu noisy, blur_sigma terlalu rendah

**Solusi:**
```bash
# Tambah Gaussian Blur
python edge_detect.py photo.jpg --blur-sigma 2.0 --method canny

# Atau pakai threshold tinggi (sobel)
python edge_detect.py photo.jpg --method sobel --threshold 100
```

```python
# Python API
result = detect_edges(
    "photo.jpg",
    method="canny",
    blur_sigma=2.5  # Increase blur
)
```

---

### 3. Detail Halus Hilang dari Hasil

**Gejala:** Edge yang seharusnya terdeteksi malah missing

**Penyebab:** 
- Threshold terlalu tinggi
- Blur_sigma terlalu tinggi

**Solusi:**
```bash
# Turunkan threshold (Canny low)
python edge_detect.py photo.jpg --low-threshold 20 --high-threshold 80

# Atau gunakan Laplacian
python edge_detect.py photo.jpg --method laplacian --blur-sigma 1.0
```

```python
# Python API
result = detect_edges(
    "photo.jpg",
    method="canny",
    low_threshold=20,   # Lower = more edges
    high_threshold=80,
    blur_sigma=1.0      # Less blur = more detail
)
```

---

### 4. Edge Tidak Terhubung/Terputus

**Gejala:** Edge garis putus-putus, tidak continuous

**Penyebab:** High threshold terlalu tinggi (hanya strong edges)

**Solusi:**
```bash
# Turunkan high threshold
python edge_detect.py photo.jpg --high-threshold 200 --low-threshold 50

# Atau pakai method dengan post-processing
python edge_detect.py photo.jpg --method canny --low-threshold 30
```

---

### 5. Terlalu Banyak False Edges

**Gejala:** Background atau area smooth juga terdeteksi sebagai edge

**Penyebab:** Threshold terlalu rendah (sensitif)

**Solusi:**
```bash
# Naikkan threshold
python edge_detect.py photo.jpg --method sobel --threshold 120

# Atau pakai Canny dengan high threshold tinggi
python edge_detect.py photo.jpg --high-threshold 180
```

---

### 6. Error: "File not found"

**Gejala:**
```
ERROR: File not found: photo.jpg
```

**Penyebab:** Path gambar salah atau file tidak ada

**Solusi:**
```bash
# Gunakan path absolut
python edge_detect.py "C:/Users/WORKPLUS/Downloads/photo.jpg"

# Atau pindahkan file ke folder project
# Kemudian: python edge_detect.py photo.jpg

# Test dengan demo (no file needed)
python edge_detect.py --demo
```

---

### 7. GUI Tidak Jalan

**Gejala:** Error saat `python gui.py`

**Penyebab:** Tkinter atau library lain missing

**Solusi:**
```bash
# Tkinter biasanya sudah built-in Python
# Jika error, install:

# Ubuntu/Debian:
sudo apt-get install python3-tk

# macOS:
brew install python-tk

# Windows: Reinstall Python dengan "tcl/tk and IDLE" option
```

---

### 8. GUI Sangat Lambat / Freezing

**Gejala:** Aplikasi hang saat processing

**Penyebab:** GUI thread blocking

**Solusi:**
- ✓ Normal, aplikasi menggunakan threading
- Processing di background, GUI responsive
- Tunggu sampai progress bar selesai

**Prevention:**
```python
# Developer: Gunakan threading (sudah implemented)
thread = threading.Thread(target=process_worker, daemon=True)
thread.start()
```

---

### 9. Output Gambar Terlalu Kecil/Besar

**Gejala:** Dimensi output berbeda dari input

**Penyebab:** Image dipixelated atau downsampled saat preview

**Solusi:** Normal untuk GUI preview
- GUI resize untuk fit canvas (350×450px)
- File output simpan dengan resolusi original
- Check file output, resolution sesuai original

---

### 10. Cannot Find comparison.png

**Gejala:** File comparison tidak terbuat setelah compare

**Penyebab:** Working directory berbeda

**Solusi:**
```bash
# Check current directory
python -c "import os; print(os.getcwd())"

# File akan tersimpan di:
# - Folder tempat python dijalankan
# - Biasanya: PCD-Tugas/ folder

# Cari file:
ls -la comparison.png  # Linux/macOS
dir comparison.png     # Windows
```

---

## Tips & Trik

### 💡 Tip 1: Menemukan Parameter Optimal

```bash
# Testing framework
for sigma in 0.5 1.0 1.5 2.0 2.5; do
  python edge_detect.py photo.jpg \
    --method canny \
    --blur-sigma $sigma \
    --output "test_blur_${sigma}.png"
done

# Bandingkan hasil untuk memilih blur terbaik
```

### 💡 Tip 2: Batch Processing Otomatis

```bash
# Process semua jpg di folder
for file in *.jpg; do
  python edge_detect.py "$file" --method canny \
    --output "edges_${file}"
  echo "✓ Processed: $file"
done
```

```python
# Python script untuk batch
from pathlib import Path
from edgelib import detect_edges

for image_file in Path(".").glob("*.jpg"):
    result = detect_edges(str(image_file), method="canny")
    output = f"edges_{image_file.stem}.png"
    result.save(output)
    print(f"✓ Saved: {output}")
```

### 💡 Tip 3: Artistic Effects dengan Heavy Blur

```bash
# Smooth, artistic look
python edge_detect.py photo.jpg \
  --blur-sigma 3.0 \
  --method canny \
  --output "artistic_sketch.png"
```

### 💡 Tip 4: Publication Quality

```bash
# High quality untuk publish
python edge_detect.py photo.jpg \
  --method canny \
  --low-threshold 40 \
  --high-threshold 120 \
  --blur-sigma 1.4 \
  --output "publication.png"
```

### 💡 Tip 5: Speed vs Quality Trade-off

```bash
# Jika butuh CEPAT:
python edge_detect.py photo.jpg --method roberts
# ~10ms vs ~50ms Canny

# Jika butuh QUALITY:
python edge_detect.py photo.jpg --method canny
# Best quality, worth the 40ms extra time
```

### 💡 Tip 6: Combining Methods Programmatically

```python
from edgelib import detect_edges_all

# Dapatkan semua hasil
all_results = detect_edges_all("photo.jpg")

# Bandingkan pixel-wise
import numpy as np

canny_result = all_results["canny"]
sobel_result = all_results["sobel"]

# Buat overlay atau composite
canny_arr = np.array(canny_result)
sobel_arr = np.array(sobel_result)

# Average
combined = (canny_arr + sobel_arr) / 2

from edgelib import to_pil
combined_img = to_pil(combined)
combined_img.save("combined_edges.png")
```

### 💡 Tip 7: Parameter Tuning Guide

**Untuk Beginners:**
```bash
python edge_detect.py photo.jpg
# Gunakan default = CANNY, works great!
```

**Untuk Enthusiasts:**
```bash
# Test multiple
python edge_detect.py photo.jpg --compare
# See semuanya, pilih favorite
```

**Untuk Advanced:**
```bash
# Manual tuning per case
- Noisy image    → high blur_sigma (2.0-3.0)
- Clean image    → low blur_sigma (0.5-1.0)
- Need detail    → low threshold
- Need clean     → high threshold
```

---

## Kesimpulan

### 🎓 Yang Telah Dipelajari

1. **Konsep:** Edge detection = deteksi perubahan intensitas
2. **Metode:** 6 algoritma berbeda, masing-masing punya strength
3. **Tools:** GUI, CLI, dan Python API untuk berbagai use case
4. **Parameter:** Tuning untuk hasil optimal sesuai need
5. **Best Practice:** Canny untuk general purpose

### 🚀 Next Steps

```
1. Jalankan GUI:
   python gui.py

2. Coba berbagai metode dengan gambar Anda

3. Explore parameter tuning untuk hasil optimal

4. Share hasil Anda! 🎨
```

### 📞 Quick Reference

| Task | Command |
|------|---------|
| Buka GUI | `python gui.py` |
| Process 1 gambar | `python edge_detect.py photo.jpg` |
| Compare semua | `python edge_detect.py photo.jpg --compare` |
| Try demo | `python edge_detect.py --demo` |
| Custom parameter | `python edge_detect.py photo.jpg --method canny --low-threshold 30` |
| Python API | `from edgelib import detect_edges` |
| Help | `python edge_detect.py --help` |

---

**Dibuat dengan ❤️ oleh mjamilsalamalfaris**  
**Semoga panduan ini membantu! Happy edge detecting! 🎨✨**
