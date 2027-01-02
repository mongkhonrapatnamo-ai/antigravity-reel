import json
import whisper

SCENE_PLAN = [
    ("hook", 0.00, 4.35, 0.15, [
        "เช้าวันจันทร์", "ที่ซวยที่สุด", "ผอ.เหล็กสุ่มตรวจ", "กระเป๋าหน้าประตู!"
    ]),
    ("s1", 4.35, 4.70, 0.20, [
        "บอสดันแอบเอา", "กล่องปริศนามาโรงเรียน", "ทั้งมิ้นท์ทั้งไทเกอร์", "ห้ามไม่ทัน!"
    ]),
    ("s2", 9.05, 4.90, 0.15, [
        "มิ้นท์กระซิบให้รีบซ่อน", "แต่ไทเกอร์ดันตกใจ", "จนเผลอกระโดด", "เตะกระเป๋า!"
    ]),
    ("s3", 13.95, 4.45, 0.15, [
        "กล่องลอยข้ามหัวทุกคน", "แล้วตกลงไป", "ตรงหน้าผอ.เหล็ก", "แบบเป๊ะๆ!"
    ]),
    ("s4", 18.40, 5.30, 0.15, [
        "เงียบทั้งโรงเรียน!", "ผอ.เหล็กลดแว่นลงช้าๆ", "แล้วจ้องมาที่", "แก๊งห้องบ๊วย!"
    ]),
    ("s5", 23.70, 4.95, 0.15, [
        "บอสตะโกนคำเดียว", "วิ่ง!", "ทั้งสามคนพุ่งหนี", "เข้าตึกวิทย์ทันที!"
    ]),
    ("s6", 28.65, 5.35, 0.20, [
        "ในกล่องนั้น", "มีอะไรกันแน่?"
    ]),
]

model = whisper.load_model("base")
all_captions = []

for sid, s_start, s_dur, vo_offset, phrases in SCENE_PLAN:
    wav_path = f"assets/audio/vo_{sid}.mp3"
    res = model.transcribe(wav_path, language="th", word_timestamps=False, fp16=False)
    segs = res.get("segments", [])
    if segs:
        t0 = max(0.0, segs[0]["start"])
        t1 = max(t0 + 0.5, segs[-1]["end"])
    else:
        t0, t1 = 0.0, s_dur - vo_offset - 0.2
    # Distribute actual script text across Whisper speech window by character length
    total_chars = sum(len(p) for p in phrases)
    cur = t0
    scene_caps = []
    for i, p in enumerate(phrases):
        frac = len(p) / total_chars
        p_dur = (t1 - t0) * frac
        abs_start = round(s_start + vo_offset + cur, 3)
        abs_end = round(s_start + vo_offset + cur + p_dur, 3)
        scene_caps.append({
            "id": f"cap_{sid}_{i}",
            "scene": sid,
            "text": p,
            "start": abs_start,
            "end": abs_end,
            "dur": round(abs_end - abs_start, 3),
        })
        cur += p_dur
    all_captions.extend(scene_caps)
    print(f"[{sid}] whisper window {t0:.2f}-{t1:.2f}s -> {len(phrases)} phrases")

with open("assets/audio/captions.json", "w", encoding="utf-8") as f:
    json.dump(all_captions, f, ensure_ascii=False, indent=2)
print("Saved assets/audio/captions.json")
