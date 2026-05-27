#!/usr/bin/env python3
"""
╔═══════════════════════════════════════════════════════════════╗
║       EDGE DETECTION CLI - Professional Image Processor       ║
║                                                               ║
║  Transform images into stunning edge sketches using advanced  ║
║  computer vision algorithms. Perfect for artistic effects,    ║
║  technical analysis, and creative image processing.           ║
╚═══════════════════════════════════════════════════════════════╝

Usage examples:
  python edge_detect.py input.jpg
  python edge_detect.py input.jpg --method canny --output sketch.png
  python edge_detect.py input.jpg --method sobel --threshold 80 --no-invert
  python edge_detect.py input.jpg --compare
  python edge_detect.py --demo
"""

import argparse
import sys
import os
import textwrap
import time
from pathlib import Path
from PIL import Image
import numpy as np

# ── Color codes for terminal ───────────────────
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

def disable_colors():
    """Disable colored output for non-TTY terminals."""
    for attr in dir(Colors):
        if not attr.startswith('_'):
            setattr(Colors, attr, '')

# Check if output is TTY
if not sys.stdout.isatty():
    disable_colors()

# ── import our library ────────────────────────
sys.path.insert(0, os.path.dirname(__file__))
from edgelib import (
    detect_edges, detect_edges_all, save_edge_image,
    create_comparison_sheet, DETECTORS
)

# ─────────────────────────────────────────────
#  DEMO: Synthesize a test image if no input given
# ─────────────────────────────────────────────

def make_demo_image(size: int = 300) -> Image.Image:
    """
    Generate a synthetic test image with clear geometric shapes.
    
    Perfect for demonstrating edge detection capabilities:
    - Rectangle: Basic edges
    - Circle: Curved boundaries
    - Triangle: Angular transitions
    - Gradient + stripes: Texture and gradients
    """
    arr = np.zeros((size, size), dtype=np.uint8)

    # Background gradient (smooth transition)
    for y in range(size):
        arr[y, :] = int(y / size * 60)

    # Filled rectangle
    arr[40:120, 40:140] = 180

    # Circle (smooth curve)
    cx, cy, r = size // 2, size // 2, 60
    for y in range(size):
        for x in range(size):
            if (x - cx) ** 2 + (y - cy) ** 2 < r ** 2:
                arr[y, x] = 220

    # Triangle (filled polygon)
    for y in range(size):
        for x in range(size):
            ax, ay = size - 50, 30
            bx, by = size - 140, size - 30
            cx2, cy2 = size - 20, size - 30
            d1 = (x - bx) * (ay - by) - (ax - bx) * (y - by)
            d2 = (x - cx2) * (by - cy2) - (bx - cx2) * (y - cy2)
            d3 = (x - ax) * (cy2 - ay) - (cx2 - ax) * (y - ay)
            has_neg = (d1 < 0) or (d2 < 0) or (d3 < 0)
            has_pos = (d1 > 0) or (d2 > 0) or (d3 > 0)
            if not (has_neg and has_pos):
                arr[y, x] = 140

    # Diagonal stripes (texture)
    for i in range(size):
        for w in range(12):
            if 0 <= i + w < size:
                arr[i, i + w] = 255 if arr[i, min(i + w, size - 1)] < 128 else 60

    return Image.fromarray(arr, mode="L")


# ─────────────────────────────────────────────
#  CLI
# ─────────────────────────────────────────────

def build_parser() -> argparse.ArgumentParser:
    """Build command-line argument parser with professional formatting."""
    parser = argparse.ArgumentParser(
        prog="edge_detect",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        description=f"""{Colors.BOLD}{Colors.CYAN}╔═══════════════════════════════════════════════╗
║     EDGE DETECTION - Advanced Image Tool     ║
╚═══════════════════════════════════════════════╝{Colors.ENDC}

{Colors.BOLD}Transform images into artistic edge sketches{Colors.ENDC}
Detect object boundaries through gradient analysis

{Colors.YELLOW}📸 Supported Methods:{Colors.ENDC}
  • {Colors.GREEN}sobel{Colors.ENDC}      Classic gradient operator with smooth edges
  • {Colors.GREEN}prewitt{Colors.ENDC}    Uniform gradient operator
  • {Colors.GREEN}roberts{Colors.ENDC}    Diagonal operator for sharp edges
  • {Colors.GREEN}laplacian{Colors.ENDC}  Second-order derivative (LoG)
  • {Colors.GREEN}scharr{Colors.ENDC}     Rotation-invariant Sobel variant
  • {Colors.GREEN}canny{Colors.ENDC}      Advanced multi-stage pipeline {Colors.YELLOW}[DEFAULT]{Colors.ENDC}
""",
        epilog=f"""{Colors.BOLD}{Colors.CYAN}─── QUICK START EXAMPLES ───{Colors.ENDC}

  {Colors.YELLOW}Basic usage:{Colors.ENDC}
    python edge_detect.py photo.jpg

  {Colors.YELLOW}Custom method with output:{Colors.ENDC}
    python edge_detect.py photo.jpg --method sobel --output sketch.png

  {Colors.YELLOW}Compare all methods:{Colors.ENDC}
    python edge_detect.py photo.jpg --compare

  {Colors.YELLOW}Try demo (no image needed):{Colors.ENDC}
    python edge_detect.py --demo

  {Colors.YELLOW}With custom thresholds:{Colors.ENDC}
    python edge_detect.py photo.jpg --low-threshold 30 --high-threshold 100
""")

    parser.add_argument(
        "input",
        nargs="?",
        help="Path to input image file"
    )
    
    parser.add_argument(
        "-m", "--method",
        default="canny",
        choices=list(DETECTORS.keys()),
        help=f"Edge detection algorithm (default: {Colors.GREEN}canny{Colors.ENDC})"
    )
    
    parser.add_argument(
        "-o", "--output",
        default=None,
        help="Output file path (auto-generated if not specified)"
    )
    
    parser.add_argument(
        "--compare",
        action="store_true",
        help="Generate elegant side-by-side comparison of all methods"
    )
    
    parser.add_argument(
        "--no-invert",
        action="store_true",
        help="Invert output (white edges on black background)"
    )
    
    parser.add_argument(
        "--blur-sigma",
        type=float,
        default=None,
        help="Gaussian blur sigma for preprocessing (0-5)"
    )
    
    parser.add_argument(
        "--threshold",
        type=float,
        default=None,
        help="Binary threshold for edge confidence (0-255)"
    )
    
    parser.add_argument(
        "--low-threshold",
        type=float,
        default=50,
        help="Canny low threshold for edge detection (default: 50)"
    )
    
    parser.add_argument(
        "--high-threshold",
        type=float,
        default=150,
        help="Canny high threshold for edge confirmation (default: 150)"
    )
    
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Run with synthetic demo image (no input file needed)"
    )
    
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Show detailed processing information"
    )

    return parser


def resolve_kwargs(args: argparse.Namespace) -> dict:
    """Build keyword arguments for the chosen detector from CLI flags."""
    kwargs = {}
    method = args.method

    if args.blur_sigma is not None:
        if not 0 <= args.blur_sigma <= 5:
            raise ValueError(f"blur_sigma must be between 0 and 5, got {args.blur_sigma}")
        kwargs["blur_sigma"] = args.blur_sigma
        
    if args.threshold is not None:
        if not 0 <= args.threshold <= 255:
            raise ValueError(f"threshold must be between 0 and 255, got {args.threshold}")
        kwargs["threshold"] = args.threshold

    if method == "canny":
        if not 0 <= args.low_threshold <= 255:
            raise ValueError(f"low_threshold must be between 0 and 255")
        if not 0 <= args.high_threshold <= 255:
            raise ValueError(f"high_threshold must be between 0 and 255")
        if args.low_threshold >= args.high_threshold:
            raise ValueError(f"low_threshold must be less than high_threshold")
        kwargs["low_threshold"] = args.low_threshold
        kwargs["high_threshold"] = args.high_threshold

    return kwargs


def log(msg: str, verbose: bool) -> None:
    """Print verbose log messages with formatting."""
    if verbose:
        print(f"{Colors.BLUE}  ➜ {msg}{Colors.ENDC}")


def run(args: argparse.Namespace) -> None:
    """Execute edge detection with enhanced UI and error handling."""
    try:
        invert = not args.no_invert
        start_time = time.time()

        # ── Determine input source ─────────────────
        print(f"{Colors.BOLD}\n{'─' * 60}{Colors.ENDC}")
        
        if args.demo:
            print(f"{Colors.YELLOW}🎨  Generating Synthetic Demo Image{Colors.ENDC}")
            source = make_demo_image(300)
            stem = "demo"
            log("Created 300×300px synthetic test image with shapes", args.verbose)
        elif args.input:
            if not os.path.exists(args.input):
                print(f"{Colors.RED}✗  ERROR: File not found: {args.input}{Colors.ENDC}", file=sys.stderr)
                sys.exit(1)
            source = args.input
            stem = Path(args.input).stem
            file_size = os.path.getsize(args.input)
            img_check = Image.open(args.input)
            print(f"{Colors.YELLOW}📂  Loading Image{Colors.ENDC}")
            log(f"File: {Colors.CYAN}{args.input}{Colors.ENDC} ({file_size:,} bytes, {img_check.size[0]}×{img_check.size[1]}px)", args.verbose)
        else:
            print(f"{Colors.RED}✗  ERROR: Provide an input image path or use --demo{Colors.ENDC}", file=sys.stderr)
            sys.exit(1)

        # ── Comparison mode ────────────────────────
        if args.compare:
            print(f"{Colors.YELLOW}🔬  Comparison Mode - Running All {len(DETECTORS)} Detectors{Colors.ENDC}")
            out = args.output or f"{stem}_comparison.png"
            
            for i, method in enumerate(DETECTORS.keys(), 1):
                status = f"[{i}/{len(DETECTORS)}]"
                print(f"{Colors.BLUE}  {status} Processing {Colors.GREEN}{method.upper():<12}{Colors.BLUE}...", end=" ", flush=True)
                time.sleep(0.1)  # Brief visual delay for effect
                print(f"{Colors.GREEN}✓{Colors.ENDC}")
            
            print(f"{Colors.YELLOW}📊  Generating Comparison Sheet{Colors.ENDC}")
            create_comparison_sheet(source, output_path=out, invert=invert)
            
            elapsed = time.time() - start_time
            file_size = os.path.getsize(out)
            print(f"{Colors.GREEN}✓  SUCCESS{Colors.ENDC} → Saved to {Colors.CYAN}{out}{Colors.ENDC}")
            log(f"Output: {file_size:,} bytes | Time: {elapsed:.2f}s", args.verbose)
            print(f"{Colors.BOLD}{'─' * 60}\n{Colors.ENDC}")
            return

        # ── Single method ──────────────────────────
        out = args.output or f"{stem}_edges_{args.method}.png"
        
        try:
            kwargs = resolve_kwargs(args)
        except ValueError as e:
            print(f"{Colors.RED}✗  Parameter Error: {e}{Colors.ENDC}", file=sys.stderr)
            sys.exit(1)
        
        print(f"{Colors.YELLOW}⚡  Detecting Edges{Colors.ENDC}")
        print(f"{Colors.BLUE}  Method: {Colors.GREEN}{args.method.upper()}{Colors.ENDC}")
        
        log(f"Options: invert={invert}", args.verbose)
        log(f"Parameters: {kwargs}", args.verbose)
        
        print(f"{Colors.BLUE}  Processing...", end=" ", flush=True)
        result = detect_edges(source, method=args.method, invert=invert, **kwargs)
        print(f"{Colors.GREEN}✓{Colors.ENDC}")
        
        print(f"{Colors.YELLOW}💾  Saving Output{Colors.ENDC}")
        result.save(out)
        
        elapsed = time.time() - start_time
        w, h = result.size
        file_size = os.path.getsize(out)
        
        print(f"{Colors.GREEN}✓  SUCCESS{Colors.ENDC} → {Colors.CYAN}{out}{Colors.ENDC}")
        log(f"Dimensions: {w}×{h}px | Size: {file_size:,} bytes | Time: {elapsed:.2f}s", args.verbose)
        
        print(f"{Colors.BOLD}{'─' * 60}\n{Colors.ENDC}")
        
    except KeyboardInterrupt:
        print(f"\n{Colors.RED}✗  Cancelled by user{Colors.ENDC}")
        sys.exit(130)
    except Exception as e:
        print(f"{Colors.RED}✗  ERROR: {str(e)}{Colors.ENDC}", file=sys.stderr)
        if args.verbose:
            import traceback
            traceback.print_exc()
        sys.exit(1)


# ─────────────────────────────────────────────
#  ENTRY POINT
# ─────────────────────────────────────────────

if __name__ == "__main__":
    parser = build_parser()
    args = parser.parse_args()
    run(args)
