#!/usr/bin/env python3
"""Bounded, read-only checks for persisted 3D creation artifacts. No installs."""
import argparse
import json
import pathlib
import struct
import subprocess
import sys


def glb(path):
    raw = path.read_bytes()
    if len(raw) < 20:
        raise ValueError('truncated GLB')
    magic, version, size, n, kind = struct.unpack_from('<4sIIII', raw)
    if magic != b'glTF' or version != 2 or size != len(raw) or kind != 0x4E4F534A or 20+n > size:
        raise ValueError('invalid GLB header or JSON chunk')
    doc = json.loads(raw[20:20+n])
    return {'bytes': size, 'meshes': len(doc.get('meshes', [])), 'mesh_nodes': [node.get('name', '<unnamed>') for node in doc.get('nodes', []) if 'mesh' in node], 'cameras': len(doc.get('cameras', [])), 'lights': len(doc.get('extensions', {}).get('KHR_lights_punctual', {}).get('lights', [])), 'materials': len(doc.get('materials', [])), 'note': 'container metadata only; Blender import and dimension checks are separate'}


def video(path, frames, fps, size):
    data = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-count_frames', '-show_entries', 'stream=width,height,r_frame_rate,nb_read_frames:format=duration', '-of', 'json', str(path)]))
    s = data['streams'][0]
    from fractions import Fraction
    if frames is not None and int(s['nb_read_frames']) != frames:
        raise ValueError('frame count mismatch')
    if fps is not None and Fraction(s['r_frame_rate']) != Fraction(fps):
        raise ValueError('fps mismatch')
    if size is not None and tuple(map(int, size.split('x'))) != (s['width'], s['height']):
        raise ValueError('size mismatch')
    if frames is not None and fps is not None and abs(float(data['format']['duration']) - frames/fps) > .001:
        raise ValueError('duration mismatch beyond 1 ms')
    subprocess.run(['ffmpeg', '-v', 'error', '-xerror', '-i', str(path), '-map', '0:v:0', '-f', 'null', '-'], check=True)
    data['full_video_decode'] = True
    return data


def diagnostics(path):
    data = json.loads(path.read_text())
    if not data.get('ok') or not data.get('parts'):
        raise ValueError('engine evaluation not successful or has no parts')
    if data.get('boolean_approximate'):
        raise ValueError('approximate boolean result')
    parts = data['parts']
    failures = [name for name, p in parts.items() if not p.get('watertight') or any(p.get(k, 0) for k in ('non_manifold_edges', 'non_manifold_verts', 'boundary_edges', 'degenerate_faces', 'nan_verts'))]
    if failures:
        raise ValueError('invalid geometry: ' + ', '.join(failures))
    return {'part_count': len(parts), 'watertight': True, 'parts': {name: {k: p[k] for k in ('bbox_min', 'bbox_max', 'size', 'volume', 'genus', 'components') if k in p} for name, p in parts.items()}, 'warnings': data.get('warnings', []), 'lint': data.get('lint'), 'note': 'inspect warnings, assembly contacts and dimensional intent separately'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('path', type=pathlib.Path)
    parser.add_argument('--frames', type=int)
    parser.add_argument('--fps', type=int)
    parser.add_argument('--size')
    args = parser.parse_args()
    try:
        suffix = args.path.suffix.lower()
        result = glb(args.path) if suffix == '.glb' else diagnostics(args.path) if suffix == '.json' else video(args.path, args.frames, args.fps, args.size) if suffix == '.mp4' else None
        if result is None:
            raise ValueError('supported formats: GLB, engine JSON, MP4')
        print(json.dumps({'ok': True, **result}, indent=2, ensure_ascii=False))
    except (ValueError, KeyError, IndexError, OSError, subprocess.CalledProcessError) as error:
        print(json.dumps({'ok': False, 'error': str(error)}, ensure_ascii=False), file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
