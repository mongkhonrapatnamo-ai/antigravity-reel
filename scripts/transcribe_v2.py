import json
import whisper

model = whisper.load_model("base")
res = model.transcribe("assets/audio/vo_v2_10s.mp3", language="th", word_timestamps=True, fp16=False)
segs = res.get("segments", [])
print("Segments:")
for s in segs:
    print(f"  [{s['start']:.2f} - {s['end']:.2f}] {s['text']}")
    for w in s.get("words", []):
        print(f"     word [{w['start']:.2f} - {w['end']:.2f}] {w['word']}")

# Map actual script text cleanly across speech window
TEXT_PHRASES = [
    "ซวยแล้ว",
    "ผอ.สุ่มตรวจกระเป๋า!",
    "บอสดันแอบเอา",
    "กล่องปริศนามาโรงเรียน",
    "ทั้งมิ้นท์ทั้งไทเกอร์",
    "ห้ามไม่ทัน",
]
t0 = segs[0]["start"] if segs else 0.19
t1 = segs[-1]["end"] if segs else 5.44
total = sum(len(p) for p in TEXT_PHRASES)
cur = t0
caps = []
for i, p in enumerate(TEXT_PHRASES):
    d = (t1 - t0) * (len(p) / total)
    caps.append({"id": f"cap_v2_{i}", "text": p, "start": round(cur, 3), "end": round(cur + d, 3)})
    cur += d

with open("assets/audio/captions_v2.json", "w", encoding="utf-8") as f:
    json.dump(caps, f, ensure_ascii=False, indent=2)
print("\nAligned captions:", json.dumps(caps, ensure_ascii=False, indent=2))
