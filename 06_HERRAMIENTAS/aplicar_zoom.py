#!/usr/bin/env python3
"""Crea una copia con zoom progresivo centrado usando escala por cuadro sin forzar dimensiones pares."""
from fractions import Fraction
from pathlib import Path
import argparse
import json
import shutil
import subprocess
import sys


def probe(media: Path):
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0",
         "-show_entries", "stream=width,height,avg_frame_rate,r_frame_rate,nb_frames",
         "-show_entries", "format=duration", "-of", "json", str(media)],
        text=True, capture_output=True
    )
    if result.returncode:
        raise RuntimeError(result.stderr.strip() or "ffprobe falló.")
    data = json.loads(result.stdout)
    if not data.get("streams"):
        raise ValueError("El archivo no contiene una pista de video.")
    stream = data["streams"][0]
    rate = stream.get("avg_frame_rate") or stream.get("r_frame_rate") or "30/1"
    duration = float(data.get("format", {}).get("duration") or 0)
    try:
        frames = int(stream.get("nb_frames") or 0)
    except (TypeError, ValueError):
        frames = 0
    if frames <= 0 and duration > 0:
        try:
            frames = round(duration * float(Fraction(rate)))
        except (ValueError, ZeroDivisionError):
            frames = 0
    return int(stream["width"]), int(stream["height"]), rate, frames


def build_filter(width: int, height: int, frames: int, start_zoom: float, end_zoom: float, pix_fmt: str):
    if frames <= 0:
        raise ValueError("frames debe ser mayor que cero.")
    # La trayectoria usa n/frames, igual a la referencia 1080p/150 del test de aceptación.
    # La coma de min() se escapa para que FFmpeg no la interprete como separador de filtros.
    z = f"({start_zoom:.12g}+({end_zoom-start_zoom:.12g})*min(n\\,{frames})/{frames})"
    # Convertir a 4:4:4 evita que la subsampling 4:2:0 fuerce iw/ih pares durante el zoom.
    # La salida del crop conserva el tamaño solicitado; al final se vuelve al pix_fmt pedido.
    crop_x = f"({width}*{z}-{width})/2"
    crop_y = f"({height}*{z}-{height})/2"
    return (
        f"format=yuv444p,"
        f"scale=w='{width}*{z}':h='{height}*{z}':eval=frame:flags=bicubic,"
        f"crop=w={width}:h={height}:x='{crop_x}':y='{crop_y}':exact=1,"
        f"format={pix_fmt}"
    )


def main():
    parser = argparse.ArgumentParser(description="Crear una copia de video con zoom gradual centrado; nunca modifica la fuente.")
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--width", type=int, help="Ancho de salida/recorte; por defecto, el ancho fuente.")
    parser.add_argument("--height", type=int, help="Alto de salida/recorte; por defecto, el alto fuente.")
    parser.add_argument("--frames", type=int, help="Cuadros del avance de zoom; luego se mantiene el zoom final.")
    parser.add_argument("--zoom-inicial", type=float, default=1.00)
    parser.add_argument("--zoom-final", type=float, default=1.08)
    parser.add_argument("--codec", choices=("libx264", "ffv1"), default="libx264", help="ffv1 se ofrece para pruebas sintéticas sin pérdida.")
    parser.add_argument("--pix-fmt", choices=("yuv420p", "yuv444p", "gray"), default="yuv420p")
    parser.add_argument("--overwrite", action="store_true", help="Sobrescribe solo la ruta de salida indicada.")
    args = parser.parse_args()

    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        raise RuntimeError("Se requieren ffmpeg y ffprobe en PATH.")
    src = args.input.expanduser().resolve()
    dst = args.output.expanduser().resolve()
    if not src.is_file():
        raise FileNotFoundError(src)
    if src == dst:
        raise ValueError("La salida no puede ser el archivo de entrada.")
    if dst.exists() and not args.overwrite:
        raise FileExistsError(f"La salida ya existe; usa --overwrite explícitamente: {dst}")
    if not (1.00 <= args.zoom_inicial <= 1.25 and 1.00 <= args.zoom_final <= 1.25):
        raise ValueError("Los zooms deben estar entre 1.00 y 1.25.")

    source_w, source_h, rate, source_frames = probe(src)
    width = args.width or source_w
    height = args.height or source_h
    frames = args.frames or source_frames
    if width <= 0 or height <= 0 or frames <= 0:
        raise ValueError("No se pudo determinar ancho, alto o cantidad de cuadros; indícalos explícitamente.")
    if source_w < width or source_h < height:
        raise ValueError("El recorte de salida no puede ser mayor que el video fuente.")
    if abs((source_w / source_h) - (width / height)) > 0.001:
        raise ValueError("El aspecto de salida debe coincidir con el del material fuente; no se estira la imagen.")
    if source_frames and frames > source_frames:
        raise ValueError(f"--frames ({frames}) supera los cuadros fuente detectados ({source_frames}).")
    if args.codec == "libx264" and args.pix_fmt == "gray":
        raise ValueError("--pix-fmt gray se reserva para pruebas con --codec ffv1.")

    vf = build_filter(width, height, frames, args.zoom_inicial, args.zoom_final, args.pix_fmt)
    cmd = ["ffmpeg", "-hide_banner", "-y" if args.overwrite else "-n", "-i", str(src),
           "-map", "0:v:0", "-map", "0:a?", "-vf", vf, "-fps_mode", "passthrough"]
    if args.codec == "libx264":
        cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", args.pix_fmt, "-c:a", "aac", "-b:a", "192k"]
    else:
        cmd += ["-c:v", "ffv1", "-level", "3", "-pix_fmt", args.pix_fmt, "-c:a", "pcm_s16le"]
    cmd += ["-movflags", "+faststart"] if dst.suffix.lower() in {".mp4", ".mov"} and args.codec == "libx264" else []
    cmd += [str(dst)]
    result = subprocess.run(cmd)
    if result.returncode:
        raise RuntimeError(f"FFmpeg terminó con código {result.returncode}. La fuente no se modificó.")
    print(f"Render creado: {dst.name} ({width}x{height}, {frames} cuadros de zoom, {rate} fps, {args.zoom_inicial:.2f}→{args.zoom_final:.2f})")
    print(f"Filtro: {vf}")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
