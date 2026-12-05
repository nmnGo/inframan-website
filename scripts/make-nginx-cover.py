#!/usr/bin/env python3
"""Render the site and incident share cards with the current brand typography."""
import base64
import subprocess
import tempfile
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'dist/assets/blog'
OUT.mkdir(parents=True, exist_ok=True)

def font(name, weight):
    source = TTFont(ROOT / 'dist/assets/fonts' / name)
    return instantiateVariableFont(source, {'wght':weight}, inplace=False)

rubik = font('rubik-latin.woff2', 650)
mono = font('jetbrains-mono-latin-wght-normal.woff2', 600)

def text_paths(value, x, y, size, face=rubik, color='#f9f3ff'):
    glyphs = face.getGlyphSet()
    cmap = face.getBestCmap()
    scale = size / face['head'].unitsPerEm
    cursor = x
    paths = []
    for char in value:
        name = cmap.get(ord(char), '.notdef')
        pen = SVGPathPen(glyphs)
        glyphs[name].draw(pen)
        path = pen.getCommands()
        if path:
            paths.append(f'<path fill="{color}" transform="translate({cursor:.3f} {y}) scale({scale:.6f} {-scale:.6f})" d="{path}"/>')
        cursor += face['hmtx'][name][0] * scale
    return ''.join(paths)

logo = base64.b64encode((ROOT/'dist/assets/inframan-logo.png').read_bytes()).decode()
parts = ['<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1200" height="630" viewBox="0 0 1200 630">',
    '<rect width="1200" height="630" fill="#211632"/>',
    '<rect x="34" y="34" width="1132" height="562" rx="22" fill="#2d2041" stroke="#55446b"/>',
    '<path d="M70 134H1130M70 490H1130" stroke="#55446b"/>',
    f'<image x="65" y="56" width="62" height="62" xlink:href="data:image/png;base64,{logo}"/>',
    text_paths('inframan', 138, 99, 35, mono),
    text_paths('SECURITY / OPERATIONS', 735, 95, 20, mono, '#cec0dd'),
    text_paths('NGINX2Root', 70, 230, 75),
    text_paths('Patch. Restart. Verify.', 70, 331, 70),
    '<rect x="72" y="368" width="66" height="4" fill="#60d9bd"/>',
    text_paths('A practical guide to the running service.', 70, 430, 30, rubik, '#e2d9ee'),
    text_paths('NGINX 1.30.7 / 1.31.9', 70, 546, 25, mono, '#60d9bd'),
    text_paths('19 NOVEMBER 2026', 828, 546, 20, mono, '#cec0dd'),
    '</svg>']
svg = OUT / 'nginx2root-social.svg'
png = OUT / 'nginx2root-social.png'
svg.write_text(''.join(parts))
subprocess.run(['inkscape', str(svg), '--export-filename='+str(png)], check=True)

social = [
    '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1200" height="630">',
    '<rect width="1200" height="630" fill="#211632"/>',
    '<rect x="34" y="34" width="1132" height="562" rx="22" fill="#2d2041" stroke="#55446b"/>',
    '<path d="M76 153H1124M76 495H1124" stroke="#55446b"/>',
    f'<image x="75" y="63" width="62" height="62" xlink:href="data:image/png;base64,{logo}"/>',
    text_paths('inframan', 145, 110, 43),
    text_paths('Your cloud.', 74, 291, 96, color='#d9f6a6'),
    text_paths('Less DevOps work.', 74, 399, 96),
    text_paths('getinframan.online', 76, 549, 26, mono, '#cec0dd'),
    '</svg>',
]
with tempfile.TemporaryDirectory() as temporary:
    source = Path(temporary) / 'inframan-social.svg'
    source.write_text(''.join(social))
    destination = ROOT / 'dist/assets/inframan-social.png'
    subprocess.run(['inkscape', str(source), '--export-filename='+str(destination)], check=True)
