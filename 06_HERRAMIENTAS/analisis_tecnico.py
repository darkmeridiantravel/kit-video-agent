#!/usr/bin/env python3
"""Diagnóstico técnico no destructivo de un archivo audiovisual con ffprobe/FFmpeg."""
from pathlib import Path
import argparse
import json
import re
import shutil
import subprocess
import sys


def call(cmd):
    return subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)


def require(tool):
    if not shutil.which(tool):
        raise RuntimeError(f'No se encontró {tool} en PATH.')


def main():
    ap = argparse.ArgumentParser(description='Reporta metadatos, negros, silencios y ebur128; nunca edita el medio.')
    ap.add_argument('media', type=Path)
    ap.add_argument('--black-min', type=float, default=0.5, help='Duración mínima de negro, segundos (default 0.5).')
    ap.add_argument('--black-pixel-threshold', type=float, default=0.10)
    ap.add_argument('--silence-threshold', default='-45dB')
    ap.add_argument('--silence-min', type=float, default=0.5)
    ap.add_argument('--json-out', type=Path)
    args = ap.parse_args()
    require('ffprobe'); require('ffmpeg')
    media = args.media.expanduser().resolve()
    if not media.is_file():
        ap.error(f'No existe el archivo: {media}')
    probe = call(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(media)])
    if probe.returncode:
        raise RuntimeError(probe.stderr.strip() or 'ffprobe falló.')
    info = json.loads(probe.stdout)
    streams = info.get('streams', [])
    video = next((s for s in streams if s.get('codec_type') == 'video'), None)
    audio = next((s for s in streams if s.get('codec_type') == 'audio'), None)
    report = {
        'file': media.name,
        'duration_seconds': float(info.get('format',{}).get('duration',0) or 0),
        'format_name': info.get('format',{}).get('format_name'),
        'video': None,
        'audio': None,
        'black_intervals': [],
        'silence_intervals': [],
        'ebur128': None,
        'notes': ['Detección automática: revisar visual/auditivamente antes de decidir cortes. No modifica el archivo.']
    }
    if video:
        report['video'] = {k:video.get(k) for k in ('codec_name','width','height','avg_frame_rate','r_frame_rate','pix_fmt')}
        cmd = ['ffmpeg','-hide_banner','-nostats','-i',str(media),'-vf',f"blackdetect=d={args.black_min}:pix_th={args.black_pixel_threshold}",'-an','-f','null','-']
        result = call(cmd)
        text = result.stderr
        starts = re.finditer(r'black_start:([\d.]+)\s+black_end:([\d.]+)\s+black_duration:([\d.]+)', text)
        report['black_intervals'] = [{'start':float(m.group(1)),'end':float(m.group(2)),'duration':float(m.group(3))} for m in starts]
        if result.returncode:
            report['notes'].append('La pasada blackdetect devolvió error; revisar stderr antes de interpretar el resultado.')
    if audio:
        report['audio'] = {k:audio.get(k) for k in ('codec_name','sample_rate','channels','channel_layout')}
        silence = call(['ffmpeg','-hide_banner','-nostats','-i',str(media),'-af',f"silencedetect=noise={args.silence_threshold}:d={args.silence_min}",'-f','null','-'])
        st = silence.stderr
        starts = list(re.finditer(r'silence_start:\s*([\d.]+)', st))
        ends = list(re.finditer(r'silence_end:\s*([\d.]+)(?:\s*\|\s*silence_duration:\s*([\d.]+))?', st))
        report['silence_intervals'] = [{'start':float(m.group(1)), 'end':float(e.group(1)), 'duration':float(e.group(2)) if e.group(2) else None} for m,e in zip(starts,ends)]
        ebur = call(['ffmpeg','-hide_banner','-nostats','-i',str(media),'-vn','-af','ebur128=peak=true','-f','null','-'])
        et = ebur.stderr
        def last(pattern):
            matches = re.findall(pattern, et)
            return matches[-1] if matches else None
        integrated = last(r'\bI:\s*(-?[\d.]+)\s*LUFS')
        lra = last(r'\bLRA:\s*([\d.]+)\s*LU')
        peak = last(r'\bPeak:\s*(-?[\d.]+)\s*dBFS')
        report['ebur128'] = {'integrated_lufs':float(integrated) if integrated else None,'lra_lu':float(lra) if lra else None,'true_peak_dbfs':float(peak) if peak else None}
        if silence.returncode or ebur.returncode:
            report['notes'].append('Una pasada de audio devolvió error; revisar stderr de la herramienta.')
    else:
        report['notes'].append('El archivo no contiene stream de audio; se omitieron silencios y ebur128.')
    output = json.dumps(report,ensure_ascii=False,indent=2)
    print(output)
    if args.json_out:
        out = args.json_out.expanduser().resolve()
        if out == media:
            raise RuntimeError('La ruta JSON no puede sobrescribir el medio de entrada.')
        out.parent.mkdir(parents=True,exist_ok=True)
        out.write_text(output+'\n',encoding='utf-8')

if __name__ == '__main__':
    try:
        main()
    except Exception as exc:
        print(f'ERROR: {exc}',file=sys.stderr)
        raise SystemExit(1)
