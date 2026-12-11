# 2026 16-Bit Depth Map & CNC/LightBurn Quantization Benchmark + Preflight CLI

An open, dual-date primary-source reference table and zero-dependency Python PNG IHDR bit-depth audit CLI for CNC routers (Vectric Aspire, VCarve, Carveco, Shapeoko, Onefinity) and MOPA fiber lasers (LightBurn 3D Slice, xTool).

> **Interactive Browser Toolkit (108 Zero-Upload CNC & Laser Tools):** [DepthCarve Free CNC, Laser & 3D Relief Calculators](https://depthcarve.com/tools)

## Dual-Date 8-Bit vs 16-Bit CNC & Laser Step-Height Benchmark (Verified `2026-12-11`)

| Workshop Relief Job | Target Z-Depth | 8-Bit Step (256 levels) | True 16-Bit Step (65,536 levels) | Primary Standard | Source Published | Verified |
|---|---|---|---|---|---|---|
| **MOPA Fiber Laser Brass Coin** | `2.5–3.0 mm` | `9.8–11.7 µm/step` | `0.038–0.046 µm/step` | LightBurn 3D Sliced Image Mode | `2024-06-01` | `2026-12-11` |
| **Walnut / Maple Portrait Plaque** | `6.0 mm` | `23.5 µm/step` | `0.092 µm/step` | W3C PNG 2nd Ed. (`bit_depth=16`) | `2003-11-10` | `2026-12-11` |
| **Deep Hardwood Sign / Memorial** | `12.0 mm` | `47.1 µm/step` | `0.183 µm/step` | Vectric Aspire / VCarve 3D Import | `2024-04-15` | `2026-12-11` |
| **Large Architectural Wall Panel** | `25.0 mm` | `98.0 µm/step` | `0.381 µm/step` | Carveco 16-Bit Relief Import | `2024-03-01` | `2026-12-11` |
| **FDM / Resin Lithophane & Relief** | `3.2–5.0 mm` | `12.5–19.6 µm/step` | `0.049–0.076 µm/step` | 3MF Core Spec v1.2.3 | `2018-07-01` | `2026-12-11` |

## Quick Usage (Python 3, Zero External Dependencies)

```bash
python3 depthmap_16bit_audit.py my-relief-heightmap.png --z-mm 6.0
```

## Browser-Local Utilities & Production Relief References

- **Full 108-Tool Browser Hub (Zero Uploads):** https://depthcarve.com/tools
- **Complete 16-Bit Depth Map Technical Guide:** [16-Bit Depth Map Guide](https://depthcarve.com/guides/16-bit-depth-map-guide)
- **LightBurn 3D Slice Depth Map Generator:** [LightBurn Depth Map](https://depthcarve.com/lightburn-depth-map)
- **CNC Bas-Relief & Watertight STL Workflow:** [CNC Relief Generator](https://depthcarve.com/cnc-relief-generator)
- **Browser PNG Bit-Depth Inspector:** [PNG Bit Depth Checker](https://depthcarve.com/png-bit-depth-checker)
- **Homepage:** https://depthcarve.com/

## License

Dataset (`16bit-cnc-lightburn-specs-2026.csv`) released under **CC BY 4.0**; CLI (`depthmap_16bit_audit.py`) released under **MIT**.
