#!/usr/bin/env python3
"""Zero-dependency CLI to inspect PNG IHDR bit depth (8-bit vs true 16-bit grayscale) and calculate physical CNC/Laser Z-step size in microns.

Browser counterpart (108 zero-upload CNC & Laser tools): https://depthcarve.com/tools
Interactive PNG Bit Depth Checker: https://depthcarve.com/png-bit-depth-checker
"""
import argparse, struct, sys
from pathlib import Path

def inspect_png_ihdr(path: Path, z_mm: float):
    data = path.read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("Error: not a valid PNG file.")
    w, h, bit_depth, color_type = struct.unpack(">IIBB", data[16:26])
    levels = 65536 if bit_depth == 16 else 256
    step_um = (z_mm * 1000.0) / max(levels - 1, 1)
    ctype_map = {0: "Grayscale (1-channel)", 2: "RGB", 3: "Indexed", 4: "Grayscale+Alpha", 6: "RGBA"}
    verdict = "PASS (True 16-bit 1-channel grayscale container)" if (bit_depth == 16 and color_type == 0) else "WARN (Not 16-bit 1-channel grayscale — risk of CNC/Laser stair-stepping)"
    print(f"File: {path.name} | {w}x{h} px | bit_depth={bit_depth} | color_type={color_type} ({ctype_map.get(color_type, 'Other')})")
    print(f"At Z={z_mm:.2f} mm -> theoretical step height = {step_um:.4f} um/step ({levels} levels)")
    print(f"Verdict: {verdict}")
    print("Full 16-bit depth map guide & browser checker: https://depthcarve.com/guides/16-bit-depth-map-guide")

if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Inspect PNG IHDR bit depth and CNC/Laser Z-step quantization.")
    p.add_argument("png", type=Path, help="Path to PNG heightmap")
    p.add_argument("--z-mm", type=float, default=6.0, help="Target relief Z-depth in millimeters (default: 6.0)")
    a = p.parse_args()
    inspect_png_ihdr(a.png, a.z_mm)
