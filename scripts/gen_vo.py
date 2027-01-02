import asyncio
import json
import edge_tts

VOICE = "th-TH-NiwatNeural"
RATE = "+6%"

# Scene-by-scene narration (Scene 6 edited per user request: no CTA voiceover, cliffhanger question only)
SEGMENTS = [
    ("hook", "เช้าวันจันทร์ที่ซวยที่สุด ผอ.เหล็กสุ่มตรวจกระเป๋าหน้าประตู!"),
    ("s1", "บอสดันแอบเอากล่องปริศนามาโรงเรียน ทั้งมิ้นท์ทั้งไทเกอร์ ห้ามไม่ทัน!"),
    ("s2", "มิ้นท์กระซิบให้รีบซ่อน แต่ไทเกอร์ดันตกใจจนเผลอกระโดดเตะกระเป๋า!"),
    ("s3", "กล่องลอยข้ามหัวทุกคน แล้วตกลงไปตรงหน้าผอ.เหล็ก แบบเป๊ะๆ!"),
    ("s4", "เงียบทั้งโรงเรียน! ผอ.เหล็กลดแว่นลงช้าๆ แล้วจ้องมาที่แก๊งห้องบ๊วย!"),
    ("s5", "บอสตะโกนคำเดียว วิ่ง! ทั้งสามคนพุ่งหนีเข้าไปในตึกวิทย์ทันที!"),
    ("s6", "ในกล่องนั้นมีอะไรกันแน่?"),
]

async def main():
    meta = []
    for key, text in SEGMENTS:
        out_path = f"assets/audio/vo_{key}.mp3"
        comm = edge_tts.Communicate(text, VOICE, rate=RATE)
        await comm.save(out_path)
        meta.append({"id": key, "text": text, "file": out_path})
        print(f"Saved {out_path}")
    with open("assets/audio/vo_segments.json", "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)

asyncio.run(main())
