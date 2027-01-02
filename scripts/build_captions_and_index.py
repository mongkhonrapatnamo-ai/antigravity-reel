import json
import html

with open("assets/audio/captions.json", "r", encoding="utf-8") as f:
    caps = json.load(f)

# Build captions.html sub-composition
cap_divs = []
cap_tweens = []
for c in caps:
    cid = c["id"]
    txt = html.escape(c["text"])
    st = c["start"]
    en = c["end"]
    dur = max(0.25, round(en - st, 3))
    # One group visible at a time, centered lower-middle safe zone (y ~ 1095px, bottom < 1248px)
    cap_divs.append(f'    <div id="{cid}" class="cap-item">{txt}</div>')
    cap_tweens.append(
        f'    tl.fromTo("#{cid}", {{ opacity: 0, scale: 0.88, y: 14 }}, '
        f'{{ opacity: 1, scale: 1, y: 0, duration: 0.14, ease: "back.out(2)" }}, {st:.3f});'
    )
    cap_tweens.append(
        f'    tl.to("#{cid}", {{ opacity: 0, y: -6, duration: 0.10, ease: "power2.in" }}, {max(st + 0.16, en - 0.10):.3f});'
    )
    cap_tweens.append(
        f'    tl.set("#{cid}", {{ opacity: 0, visibility: "hidden" }}, {en:.3f});'
    )

captions_html = f"""<template>
  <style>
    @font-face {{
      font-family: "KanitLocal";
      src: url("assets/fonts/Kanit-ExtraBold.ttf") format("truetype");
      font-weight: 800;
    }}
    #root {{
      position: absolute;
      inset: 0;
      pointer-events: none;
      font-family: "KanitLocal", sans-serif;
    }}
    .cap-layer {{
      position: absolute;
      left: 0;
      right: 0;
      top: 1090px;
      height: 130px;
      overflow: visible;
    }}
    .cap-item {{
      position: absolute;
      left: 90px;
      right: 90px;
      top: 0;
      text-align: center;
      font-size: 52px;
      font-weight: 800;
      line-height: 1.2;
      color: #ffd400;
      background: rgba(11, 14, 23, 0.86);
      border: 4px solid rgba(255, 212, 0, 0.85);
      border-radius: 18px;
      padding: 12px 28px;
      box-shadow: 0 10px 30px rgba(0, 0, 0, 0.65);
      opacity: 0;
      box-sizing: border-box;
      white-space: nowrap;
    }}
  </style>
  <div id="root" data-composition-id="captions" data-width="1080" data-height="1920">
    <div class="cap-layer" data-layout-allow-caption-zone>
{chr(10).join(cap_divs)}
    </div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{chr(10).join(cap_tweens)}
    window.__timelines["captions"] = tl;
  </script>
</template>
"""

with open("compositions/captions.html", "w", encoding="utf-8") as f:
    f.write(captions_html)

# Build root index.html (1080x1920, 34.0s)
index_html = """<!DOCTYPE html>
<html lang="th" data-composition-variables='[
  {"id":"accent","type":"color","label":"Accent Color","default":"#ffd400"},
  {"id":"bg","type":"color","label":"Background","default":"#0b0e17"}
]'>
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>แก๊งเด็กห้องบ๊วย ปะทะ ผอ.สายโหด — EP.1</title>
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
    <style>
      * { box-sizing: border-box; }
      html, body {
        margin: 0;
        padding: 0;
        width: 1080px;
        height: 1920px;
        overflow: hidden;
        background: #0b0e17;
      }
      #root {
        position: relative;
        width: 1080px;
        height: 1920px;
        overflow: hidden;
        background: #0b0e17;
      }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="34" data-width="1080" data-height="1920">
      <!-- Scenes (back to front track lane 1) -->
      <div id="hook" class="clip" data-composition-id="hook" data-composition-src="compositions/hook.html"
           data-start="0" data-duration="4.35" data-track-index="1" data-track-kind="graphics"
           data-width="1080" data-height="1920" style="z-index:1;"></div>

      <div id="s1" class="clip" data-composition-id="s1" data-composition-src="compositions/s1.html"
           data-start="4.35" data-duration="4.70" data-track-index="1" data-track-kind="graphics"
           data-width="1080" data-height="1920" style="z-index:2;"></div>

      <div id="s2" class="clip" data-composition-id="s2" data-composition-src="compositions/s2.html"
           data-start="9.05" data-duration="4.90" data-track-index="1" data-track-kind="graphics"
           data-width="1080" data-height="1920" style="z-index:3;"></div>

      <div id="s3" class="clip" data-composition-id="s3" data-composition-src="compositions/s3.html"
           data-start="13.95" data-duration="4.45" data-track-index="1" data-track-kind="graphics"
           data-width="1080" data-height="1920" style="z-index:4;"></div>

      <div id="s4" class="clip" data-composition-id="s4" data-composition-src="compositions/s4.html"
           data-start="18.40" data-duration="5.30" data-track-index="1" data-track-kind="graphics"
           data-width="1080" data-height="1920" style="z-index:5;"></div>

      <div id="s5" class="clip" data-composition-id="s5" data-composition-src="compositions/s5.html"
           data-start="23.70" data-duration="4.95" data-track-index="1" data-track-kind="graphics"
           data-width="1080" data-height="1920" style="z-index:6;"></div>

      <div id="s6" class="clip" data-composition-id="s6" data-composition-src="compositions/s6.html"
           data-start="28.65" data-duration="5.35" data-track-index="1" data-track-kind="graphics"
           data-width="1080" data-height="1920" style="z-index:7;"></div>

      <!-- Captions overlay track lane 2 -->
      <div id="captions" class="clip" data-composition-id="captions" data-composition-src="compositions/captions.html"
           data-start="0" data-duration="34" data-track-index="2" data-track-kind="captions"
           data-width="1080" data-height="1920" style="z-index:20;"></div>

      <!-- Voiceover track lane 3 (edge-tts th-TH-NiwatNeural) -->
      <audio id="vo_hook" class="clip" src="assets/audio/vo_hook.mp3" data-start="0.15" data-duration="3.94" data-volume="1.05" data-track-index="3"></audio>
      <audio id="vo_s1" class="clip" src="assets/audio/vo_s1.mp3" data-start="4.55" data-duration="4.22" data-volume="1.05" data-track-index="3"></audio>
      <audio id="vo_s2" class="clip" src="assets/audio/vo_s2.mp3" data-start="9.20" data-duration="4.44" data-volume="1.05" data-track-index="3"></audio>
      <audio id="vo_s3" class="clip" src="assets/audio/vo_s3.mp3" data-start="14.10" data-duration="3.98" data-volume="1.05" data-track-index="3"></audio>
      <audio id="vo_s4" class="clip" src="assets/audio/vo_s4.mp3" data-start="18.55" data-duration="4.82" data-volume="1.05" data-track-index="3"></audio>
      <audio id="vo_s5" class="clip" src="assets/audio/vo_s5.mp3" data-start="23.85" data-duration="4.51" data-volume="1.05" data-track-index="3"></audio>
      <audio id="vo_s6" class="clip" src="assets/audio/vo_s6.mp3" data-start="28.85" data-duration="2.33" data-volume="1.08" data-track-index="3"></audio>

      <!-- Background music lane 4 -->
      <audio id="bgm" class="clip" src="assets/audio/bgm.wav" data-start="0" data-duration="34" data-volume="0.24" data-fade-in="0.3" data-fade-out="0.8" data-track-index="4"></audio>

      <!-- SFX lane 5 -->
      <audio id="sfx_hook_boom" class="clip" src="assets/audio/sfx_boom.wav" data-start="0.32" data-duration="0.5" data-volume="0.55" data-track-index="5"></audio>
      <audio id="sfx_s1_whoosh" class="clip" src="assets/audio/sfx_whoosh.wav" data-start="4.32" data-duration="0.36" data-volume="0.38" data-track-index="5"></audio>
      <audio id="sfx_s2_kick" class="clip" src="assets/audio/sfx_thud.wav" data-start="11.27" data-duration="0.32" data-volume="0.65" data-track-index="5"></audio>
      <audio id="sfx_s3_drop" class="clip" src="assets/audio/sfx_boom.wav" data-start="15.95" data-duration="0.5" data-volume="0.65" data-track-index="5"></audio>
      <audio id="sfx_s4_alert" class="clip" src="assets/audio/sfx_alert.wav" data-start="20.85" data-duration="0.48" data-volume="0.52" data-track-index="5"></audio>
      <audio id="sfx_s5_whoosh" class="clip" src="assets/audio/sfx_whoosh.wav" data-start="23.85" data-duration="0.36" data-volume="0.48" data-track-index="5"></audio>
      <audio id="sfx_s6_sting" class="clip" src="assets/audio/sfx_sting.wav" data-start="30.92" data-duration="1.8" data-volume="0.62" data-track-index="5"></audio>
    </div>
    <script>
      window.__timelines["main"] = gsap.timeline({ paused: true });
    </script>
  </body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(index_html)

print(f"Wrote compositions/captions.html ({len(caps)} phrases) and index.html")
