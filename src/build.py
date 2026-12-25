#!/usr/bin/env python3
"""Build Shaher Masjid Clock.

  python3 src/build.py           -> index.html (web/browser version, fonts from Google)
                                    tv/app/index.html (Samsung TV app, fonts bundled in tv/app/fonts)

Edit src/clock.src.html (the page) and APP_VERSION below, then run this script.
The Ministry (MARA) timetable for Al Duqm is in src/mara_duqm_2026_2028.txt.
"""
import os, re, sys
APP_VERSION = "1.0.1"          # keep equal to <widget version> in tv/app/config.xml and <ver> in tv/sssp_config.xml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src  = open(os.path.join(ROOT, "src", "clock.src.html"), encoding="utf-8").read()
data = open(os.path.join(ROOT, "src", "mara_duqm_2026_2028.txt"), encoding="utf-8").read().strip()
if not re.fullmatch(r"\d+", data) or len(data) % 24:
    sys.exit("timetable file is damaged: expected digits, 24 per day")

page = src.replace("__DATA__", data)
page = page.replace("<span>Shaher Masjid Clock</span>", f"<span>Shaher Masjid Clock v{APP_VERSION}</span>")

# 1) web version
open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(page)

# 2) TV app version: local fonts, keep screen on
tv = re.sub(r'<link rel="preconnect"[^>]*>\n', "", page)
tv = re.sub(r'<link href="https://fonts\.googleapis\.com/css2\?[^"]*" rel="stylesheet">',
            '<link rel="stylesheet" href="fonts/fonts.css">', tv)
tv = tv.replace('noto:{n:"Noto Kufi Arabic",f:"Noto Kufi Arabic",', 'noto:{local:1,n:"Noto Kufi Arabic",f:"Noto Kufi Arabic",')
tv = tv.replace('amiri:{n:"Amiri — نسخ",f:"Amiri",', 'amiri:{local:1,n:"Amiri — نسخ",f:"Amiri",')
tv = tv.replace('function loadFont(id){const f=FONTS[id];if(!f||!f.f||', 'function loadFont(id){const f=FONTS[id];if(!f||!f.f||f.local||')
tv = tv.replace('applyLook();setDemo(location.hash.slice(1));startRotate();',
  '/* Samsung TV app: keep the screen on */\n'
  'try{if(window.tizen&&tizen.power)tizen.power.request("SCREEN","SCREEN_NORMAL")}catch(x){}\n'
  'applyLook();setDemo(location.hash.slice(1));startRotate();')
assert "fonts.googleapis.com/css2" not in tv.split("FONTS=")[0], "Google font link left in TV head"
os.makedirs(os.path.join(ROOT, "tv", "app"), exist_ok=True)
open(os.path.join(ROOT, "tv", "app", "index.html"), "w", encoding="utf-8").write(tv)
print("built index.html and tv/app/index.html, version", APP_VERSION)
