"""
╔═══════════════════════════════════════════════════════════════╗
║         EDGELIB - Professional Edge Detection Library         ║
║                                                               ║
║  Advanced image edge detection with multiple algorithms:     ║
║  Sobel, Prewitt, Canny, Laplacian, Roberts, and Scharr      ║
║                                                               ║
║  Detects object boundaries by analyzing drastic changes      ║
║  in color intensity using gradient-based operators.          ║
╚═══════════════════════════════════════════════════════════════╝
"""

import numpy as np
from PIL import Image, ImageFilter, ImageEnhance
from scipy.ndimage import convolve, gaussian_filter
from typing import Union, Tuple, Optional
import os
import logging


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(levelname)-8s │ %(message)s'
)
logger = logging.getLogger(__name__)


# ──────────────────────────────────────────────
#  TYPE ALIAS
# ──────────────────────────────────────────────
ImageLike = Union[str, Image.Image, np.ndarray]


# ──────────────────────────────────────────────
#  UTILITIES
# ──────────────────────────────────────────────

def load_image(source: ImageLike) -> np.ndarray:
    """
    Load an image from file path, PIL Image, or numpy array into normalized float32 grayscale array.
    
    Args:
        source: File path (str), PIL Image, or numpy array
        
    Returns:
        Normalized float32 grayscale numpy array
        
    Raises:
        TypeError: If source type is not supported
        FileNotFoundError: If file path doesn't exist
        ValueError: If image cannot be processed
    """
    try:
        if isinstance(source, str):
            if not os.path.exists(source):
                raise FileNotFoundError(f"Image file not found: {source}")
            img = Image.open(source).convert("L")
        elif isinstance(source, Image.Image):
            img = source.convert("L")
        elif isinstance(source, np.ndarray):
            if source.size == 0:
                raise ValueError("Input array is empty")
            if source.ndim == 3:
                # Weighted luminance: ITU-R BT.601
                img_arr = (
                    0.299 * source[:, :, 0] +
                    0.587 * source[:, :, 1] +
                    0.114 * source[:, :, 2]
                ).astype(np.float32)
                return img_arr
            elif source.ndim == 2:
                return source.astype(np.float32)
            else:
                raise ValueError(f"Unsupported array dimensions: {source.ndim}D")
        else:
            raise TypeError(f"Unsupported source type: {type(source).__name__}. Expected: str, PIL.Image, or np.ndarray")
        return np.array(img, dtype=np.float32)
    except Exception as e:
        logger.error(f"Failed to load image: {str(e)}")
        raise


def normalize(arr: np.ndarray) -> np.ndarray:
    """Normalize array values to [0, 255]."""
    mn, mx = arr.min(), arr.max()
    if mx == mn:
        return np.zeros_like(arr, dtype=np.uint8)
    return ((arr - mn) / (mx - mn) * 255).astype(np.uint8)


def to_pil(arr: np.ndarray) -> Image.Image:
    """Convert a numpy array (uint8) to a PIL Image."""
    return Image.fromarray(arr.astype(np.uint8), mode="L")


def gradient_magnitude(gx: np.ndarray, gy: np.ndarray) -> np.ndarray:
    """Compute gradient magnitude from x and y components."""
    return np.hypot(gx, gy)


def gradient_direction(gx: np.ndarray, gy: np.ndarray) -> np.ndarray:
    """Compute gradient direction in degrees."""
    return np.degrees(np.arctan2(gy, gx))


# ──────────────────────────────────────────────
#  KERNELS
# ──────────────────────────────────────────────

KERNELS = {
    "sobel_x": np.array([[-1, 0, 1],
                          [-2, 0, 2],
                          [-1, 0, 1]], dtype=np.float32),

    "sobel_y": np.array([[-1, -2, -1],
                          [ 0,  0,  0],
                          [ 1,  2,  1]], dtype=np.float32),

    "prewitt_x": np.array([[-1, 0, 1],
                            [-1, 0, 1],
                            [-1, 0, 1]], dtype=np.float32),

    "prewitt_y": np.array([[-1, -1, -1],
                            [ 0,  0,  0],
                            [ 1,  1,  1]], dtype=np.float32),

    "roberts_x": np.array([[1, 0],
                            [0, -1]], dtype=np.float32),

    "roberts_y": np.array([[0, 1],
                            [-1, 0]], dtype=np.float32),

    "laplacian": np.array([[0,  1, 0],
                            [1, -4, 1],
                            [0,  1, 0]], dtype=np.float32),

    "laplacian_diag": np.array([[1,  1, 1],
                                 [1, -8, 1],
                                 [1,  1, 1]], dtype=np.float32),

    "scharr_x": np.array([[-3, 0,  3],
                           [-10, 0, 10],
                           [-3, 0,  3]], dtype=np.float32),

    "scharr_y": np.array([[-3, -10, -3],
                           [ 0,   0,  0],
                           [ 3,  10,  3]], dtype=np.float32),
}


# ──────────────────────────────────────────────
#  DETECTOR CLASSES
# ──────────────────────────────────────────────

class SobelDetector:
    """Sobel edge detector — classic gradient-based operator with noise smoothing."""

    def __init__(self, blur_sigma: float = 1.0, threshold: Optional[float] = None):
        self.blur_sigma = blur_sigma
        self.threshold = threshold

    def detect(self, source: ImageLike) -> np.ndarray:
        gray = load_image(source)
        if self.blur_sigma > 0:
            gray = gaussian_filter(gray, sigma=self.blur_sigma)
        gx = convolve(gray, KERNELS["sobel_x"])
        gy = convolve(gray, KERNELS["sobel_y"])
        mag = gradient_magnitude(gx, gy)
        mag = normalize(mag)
        if self.threshold is not None:
            mag = (mag > self.threshold).astype(np.uint8) * 255
        return mag


class PrewittDetector:
    """Prewitt edge detector — similar to Sobel but uniform weighting."""

    def __init__(self, blur_sigma: float = 1.0, threshold: Optional[float] = None):
        self.blur_sigma = blur_sigma
        self.threshold = threshold

    def detect(self, source: ImageLike) -> np.ndarray:
        gray = load_image(source)
        if self.blur_sigma > 0:
            gray = gaussian_filter(gray, sigma=self.blur_sigma)
        gx = convolve(gray, KERNELS["prewitt_x"])
        gy = convolve(gray, KERNELS["prewitt_y"])
        mag = gradient_magnitude(gx, gy)
        mag = normalize(mag)
        if self.threshold is not None:
            mag = (mag > self.threshold).astype(np.uint8) * 255
        return mag


class RobertsDetector:
    """Roberts Cross detector — fast diagonal gradient, good for sharp edges."""

    def __init__(self, blur_sigma: float = 0.5, threshold: Optional[float] = None):
        self.blur_sigma = blur_sigma
        self.threshold = threshold

    def detect(self, source: ImageLike) -> np.ndarray:
        gray = load_image(source)
        if self.blur_sigma > 0:
            gray = gaussian_filter(gray, sigma=self.blur_sigma)
        gx = convolve(gray, KERNELS["roberts_x"])
        gy = convolve(gray, KERNELS["roberts_y"])
        mag = gradient_magnitude(gx, gy)
        mag = normalize(mag)
        if self.threshold is not None:
            mag = (mag > self.threshold).astype(np.uint8) * 255
        return mag


class LaplacianDetector:
    """Laplacian of Gaussian (LoG) detector — second-order derivative, finds zero crossings."""

    def __init__(self, blur_sigma: float = 1.5, diagonal: bool = False,
                 threshold: Optional[float] = None):
        self.blur_sigma = blur_sigma
        self.diagonal = diagonal
        self.threshold = threshold

    def detect(self, source: ImageLike) -> np.ndarray:
        gray = load_image(source)
        if self.blur_sigma > 0:
            gray = gaussian_filter(gray, sigma=self.blur_sigma)
        kernel = KERNELS["laplacian_diag"] if self.diagonal else KERNELS["laplacian"]
        lap = convolve(gray, kernel)
        lap = normalize(np.abs(lap))
        if self.threshold is not None:
            lap = (lap > self.threshold).astype(np.uint8) * 255
        return lap


class ScharrDetector:
    """Scharr detector — optimized rotation-invariant Sobel variant."""

    def __init__(self, blur_sigma: float = 0.8, threshold: Optional[float] = None):
        self.blur_sigma = blur_sigma
        self.threshold = threshold

    def detect(self, source: ImageLike) -> np.ndarray:
        gray = load_image(source)
        if self.blur_sigma > 0:
            gray = gaussian_filter(gray, sigma=self.blur_sigma)
        gx = convolve(gray, KERNELS["scharr_x"])
        gy = convolve(gray, KERNELS["scharr_y"])
        mag = gradient_magnitude(gx, gy)
        mag = normalize(mag)
        if self.threshold is not None:
            mag = (mag > self.threshold).astype(np.uint8) * 255
        return mag


class CannyDetector:
    """
    Simplified Canny edge detector.
    Pipeline: Gaussian blur → Sobel gradients → Non-maximum suppression → Hysteresis thresholding
    """

    def __init__(self, blur_sigma: float = 1.4,
                 low_threshold: float = 50,
                 high_threshold: float = 150):
        self.blur_sigma = blur_sigma
        self.low_threshold = low_threshold
        self.high_threshold = high_threshold

    def detect(self, source: ImageLike) -> np.ndarray:
        gray = load_image(source)

        # Step 1: Gaussian blur
        blurred = gaussian_filter(gray, sigma=self.blur_sigma)

        # Step 2: Gradient magnitude & direction
        gx = convolve(blurred, KERNELS["sobel_x"])
        gy = convolve(blurred, KERNELS["sobel_y"])
        mag = gradient_magnitude(gx, gy)
        angle = gradient_direction(gx, gy) % 180

        # Step 3: Non-maximum suppression
        nms = self._non_maximum_suppression(mag, angle)

        # Step 4: Double threshold + hysteresis
        edges = self._hysteresis(nms)

        return edges.astype(np.uint8) * 255

    def _non_maximum_suppression(self, mag: np.ndarray, angle: np.ndarray) -> np.ndarray:
        H, W = mag.shape
        out = np.zeros_like(mag)

        for i in range(1, H - 1):
            for j in range(1, W - 1):
                a = angle[i, j]
                m = mag[i, j]

                if (0 <= a < 22.5) or (157.5 <= a <= 180):
                    q, r = mag[i, j + 1], mag[i, j - 1]
                elif 22.5 <= a < 67.5:
                    q, r = mag[i + 1, j - 1], mag[i - 1, j + 1]
                elif 67.5 <= a < 112.5:
                    q, r = mag[i + 1, j], mag[i - 1, j]
                else:
                    q, r = mag[i - 1, j - 1], mag[i + 1, j + 1]

                if m >= q and m >= r:
                    out[i, j] = m
        return out

    def _hysteresis(self, nms: np.ndarray) -> np.ndarray:
        strong = nms >= self.high_threshold
        weak = (nms >= self.low_threshold) & ~strong
        # Connect weak pixels adjacent to strong pixels
        from scipy.ndimage import binary_dilation
        dilated = binary_dilation(strong, iterations=1)
        edges = strong | (weak & dilated)
        return edges


# ──────────────────────────────────────────────
#  HIGH-LEVEL API
# ──────────────────────────────────────────────

DETECTORS = {
    "sobel": SobelDetector,
    "prewitt": PrewittDetector,
    "roberts": RobertsDetector,
    "laplacian": LaplacianDetector,
    "scharr": ScharrDetector,
    "canny": CannyDetector,
}


def detect_edges(
    source: ImageLike,
    method: str = "sobel",
    invert: bool = True,
    **kwargs
) -> Image.Image:
    """
    High-level edge detection function.

    Args:
        source:  File path, PIL Image, or numpy array.
        method:  One of: 'sobel', 'prewitt', 'roberts', 'laplacian', 'scharr', 'canny'.
        invert:  If True, returns a white sketch on black (inverted to black on white).
        **kwargs: Passed to the chosen detector.

    Returns:
        PIL Image (grayscale) of detected edges.
    """
    method = method.lower()
    if method not in DETECTORS:
        raise ValueError(f"Unknown method '{method}'. Choose from: {list(DETECTORS.keys())}")

    detector = DETECTORS[method](**kwargs)
    edge_arr = detector.detect(source)

    if invert:
        edge_arr = 255 - edge_arr

    return to_pil(edge_arr)


def detect_edges_all(
    source: ImageLike,
    invert: bool = True,
) -> dict:
    """
    Run all edge detectors and return a dict of {method_name: PIL.Image}.
    """
    return {
        method: detect_edges(source, method=method, invert=invert)
        for method in DETECTORS
    }


def save_edge_image(
    source: ImageLike,
    output_path: str,
    method: str = "canny",
    invert: bool = True,
    **kwargs
) -> str:
    """
    Detect edges and save the result to disk.

    Returns the output path.
    """
    result = detect_edges(source, method=method, invert=invert, **kwargs)
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    result.save(output_path)
    return output_path


def create_comparison_sheet(
    source: ImageLike,
    output_path: str = "comparison.png",
    invert: bool = True,
) -> str:
    """
    Create a side-by-side comparison of all edge detection methods.
    Returns the output path.
    """
    from PIL import ImageDraw, ImageFont

    # Load original
    if isinstance(source, str):
        original = Image.open(source).convert("L")
    elif isinstance(source, Image.Image):
        original = source.convert("L")
    else:
        original = to_pil(load_image(source))

    W, H = original.size
    results = detect_edges_all(source, invert=invert)
    all_images = {"original": original, **results}
    n = len(all_images)

    cols = 4
    rows = (n + cols - 1) // cols
    PAD = 10
    LABEL_H = 28
    cell_w = W + PAD * 2
    cell_h = H + PAD * 2 + LABEL_H
    canvas = Image.new("RGB", (cols * cell_w, rows * cell_h), color=(30, 30, 30))
    draw = ImageDraw.Draw(canvas)

    for idx, (name, img) in enumerate(all_images.items()):
        col = idx % cols
        row = idx // cols
        x = col * cell_w + PAD
        y = row * cell_h + PAD
        canvas.paste(img.convert("RGB"), (x, y))
        draw.text((x, y + H + 4), name.upper(), fill=(200, 200, 200))

    canvas.save(output_path)
    return output_path
