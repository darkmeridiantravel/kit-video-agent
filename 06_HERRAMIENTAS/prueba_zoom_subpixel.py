#!/usr/bin/env python3
"""Prueba el zoom con líneas sintéticas y compara sus centroides con la trayectoria ideal suave."""
from pathlib import Path
import argparse
import json
import math
import shutil
import statistics
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
ZOOM = ROOT / "06_HERRAMIENTAS/aplicar_zoom.py"


def run(cmd):
    return subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)


def main():
    ap = argparse.ArgumentParser(description="Mide el desvío estándar de líneas respecto del zoom ideal suave.")
    ap.add_argument("--width", type=int, default=1920)
    ap.add_argument("--height", type=int, default=1080)
    ap.add_argument("--frames", type=int, default=150)
    ap.add_argument("--fps", default="30000/1001", help="La prueba usa 29.97 fps por defecto.")
    ap.add_argument("--tolerance", type=float, default=0.15, help="Máxima desviación estándar permitida en píxeles.")
    args = ap.parse_args()
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        raise RuntimeError("Se requieren ffmpeg y ffprobe.")
    if args.width != 1920 or args.height != 1080 or args.frames != 150:
        raise ValueError("La aceptación solicitada fija 1920x1080 y 150 cuadros.")
    if not ZOOM.is_file():
        raise FileNotFoundError(ZOOM)

    with tempfile.TemporaryDirectory(prefix="zoom-subpixel-") as td:
        td = Path(td)
        source = td / "lineas_sinteticas.mkv"
        output = td / "zoom_test.mkv"
        source_cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-f", "lavfi", "-i",
                      f"color=c=black:s={args.width}x{args.height}:r={args.fps}",
                      "-vf", "drawbox=x=480:y=100:w=1:h=880:color=white:t=fill,drawbox=x=1440:y=100:w=1:h=880:color=white:t=fill",
                      "-frames:v", str(args.frames), "-c:v", "ffv1", "-pix_fmt", "gray", str(source)]
        r = run(source_cmd)
        if r.returncode:
            raise RuntimeError("No se pudo crear el clip sintético: " + r.stderr.strip())
        zoom_cmd = [sys.executable, str(ZOOM), str(source), str(output), "--width", str(args.width), "--height", str(args.height),
                    "--frames", str(args.frames), "--zoom-inicial", "1.00", "--zoom-final", "1.08",
                    "--codec", "ffv1", "--pix-fmt", "gray"]
        r = run(zoom_cmd)
        if r.returncode:
            raise RuntimeError("Aplicar zoom falló: " + r.stdout + r.stderr)
        decoded = subprocess.Popen(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(output), "-f", "rawvideo", "-pix_fmt", "gray", "-"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        frame_bytes = args.width * args.height
        row_start = (args.height // 2) * args.width
        errors = []
        checked = 0
        source_lines = (480.0, 1440.0)
        center = args.width / 2.0
        radius = 8
        while True:
            frame = decoded.stdout.read(frame_bytes)
            if not frame:
                break
            if len(frame) != frame_bytes:
                decoded.kill()
                raise RuntimeError("Fotograma raw incompleto en la salida del filtro.")
            n = checked
            # Referencia solicitada: z=1+0.08*n/150; posición centrada en coordenadas de centro de píxel.
            z = 1.0 + 0.08 * n / args.frames
            row = frame[row_start:row_start + args.width]
            centroids = []
            ideals = []
            for x0 in source_lines:
                ideal = center + (x0 + 0.5 - center) * z - 0.5
                lo = max(0, math.floor(ideal) - radius)
                hi = min(args.width, math.ceil(ideal) + radius + 1)
                mass = 0.0
                moment = 0.0
                for x in range(lo, hi):
                    weight = row[x]
                    mass += weight
                    moment += x * weight
                if mass == 0:
                    decoded.kill()
                    raise RuntimeError(f"No se detectó una línea en el cuadro {n}.")
                centroid = moment / mass
                centroids.append(centroid)
                ideals.append(ideal)
            # La diferencia entre líneas simétricas elimina la traslación común del crop;
            # dividir por dos expresa el residual como desplazamiento por lado en píxeles.
            errors.append(((centroids[1] - centroids[0]) - (ideals[1] - ideals[0])) / 2.0)
            checked += 1
        stderr = decoded.stderr.read().decode("utf-8", "replace")
        code = decoded.wait()
        if code:
            raise RuntimeError("No se pudo leer la salida sintética: " + stderr.strip())
        if checked != args.frames:
            raise AssertionError(f"Se esperaban {args.frames} cuadros; se leyeron {checked}.")
        stddev = statistics.pstdev(errors)
        mean_error = statistics.fmean(errors)
        report = {
            "width": args.width, "height": args.height, "frames": checked, "fps": args.fps,
            "zoom": "1.00→1.08", "ideal_smooth_path": "z=1+0.08*n/150; centered pixel coordinates",
            "measurement": "half of symmetric-line spacing error; common crop translation cancels",
            "samples": len(errors), "mean_error_px": round(mean_error, 6),
            "stddev_error_px": round(stddev, 6), "max_abs_error_px": round(max(abs(e) for e in errors), 6),
            "tolerance_stddev_px": args.tolerance, "result": "PASS" if stddev <= args.tolerance else "FAIL"
        }
        print(json.dumps(report, ensure_ascii=False, indent=2))
        if stddev > args.tolerance:
            raise SystemExit(1)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise SystemExit(1)
