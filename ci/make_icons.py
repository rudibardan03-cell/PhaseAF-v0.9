# Membuat ikon PhaseAF (logo A: dua fase) ke proyek Android
import math, os
from PIL import Image, ImageDraw

RES = 'android/app/src/main/res'
BG, CYAN, ORANGE = '#071321', (22, 217, 231, 255), (255, 173, 76, 255)
S = 1080  # kanvas adaptive icon 108dp

def waves():
    im = Image.new('RGBA', (S, S))
    d = ImageDraw.Draw(im)
    for phase, color in ((0, CYAN), (1.6, ORANGE)):
        for i in range(621):
            x = 230 + i
            y = 540 - 185 * math.sin(i / 620 * 2 * math.pi + phase)
            d.ellipse((x - 29, y - 29, x + 29, y + 29), fill=color)
    return im

def square(fg, round_shape):
    full = Image.new('RGBA', (S, S), BG)
    full.alpha_composite(fg)
    full = full.crop((180, 180, 900, 900))  # area 72dp yang terlihat
    mask = Image.new('L', full.size)
    d = ImageDraw.Draw(mask)
    if round_shape:
        d.ellipse((0, 0, 719, 719), fill=255)
    else:
        d.rounded_rectangle((0, 0, 719, 719), 150, fill=255)
    full.putalpha(mask)
    return full

def save(im, size, folder, name):
    os.makedirs(os.path.join(RES, folder), exist_ok=True)
    im.resize((size, size), Image.LANCZOS).save(os.path.join(RES, folder, name))

def write(folder, name, text):
    os.makedirs(os.path.join(RES, folder), exist_ok=True)
    with open(os.path.join(RES, folder, name), 'w') as f:
        f.write('<?xml version="1.0" encoding="utf-8"?>\n' + text)

fg = waves()
for dens, k in (('mdpi', 1), ('hdpi', 1.5), ('xhdpi', 2), ('xxhdpi', 3), ('xxxhdpi', 4)):
    folder = 'mipmap-' + dens
    save(square(fg, False), int(48 * k), folder, 'ic_launcher.png')
    save(square(fg, True), int(48 * k), folder, 'ic_launcher_round.png')
    save(fg, int(108 * k), folder, 'ic_launcher_foreground.png')

write('values', 'phaseaf_icon.xml',
      '<resources><color name="phaseaf_icon_bg">%s</color></resources>\n' % BG)
adaptive = ('<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">\n'
            '  <background android:drawable="@color/phaseaf_icon_bg"/>\n'
            '  <foreground android:drawable="@mipmap/ic_launcher_foreground"/>\n'
            '</adaptive-icon>\n')
for name in ('ic_launcher.xml', 'ic_launcher_round.xml'):
    write('mipmap-anydpi-v26', name, adaptive)
print('Ikon PhaseAF terpasang')
