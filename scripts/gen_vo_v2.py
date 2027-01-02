import asyncio
import json
import subprocess
import edge_tts

VOICE = "th-TH-NiwatNeural"
TEXT = "ซวยแล้ว ผอ.สุ่มตรวจกระเป๋า! บอสดันแอบเอากล่องปริศนามาโรงเรียน ทั้งมิ้นท์ทั้งไทเกอร์ห้ามไม่ทัน"
OUT = "assets/audio/vo_v2_10s.mp3"

async def main():
    rate = "+0%"
    comm = edge_tts.Communicate(TEXT, VOICE, rate=rate)
    await comm.save(OUT)
    dur = float(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "csv=p=0", OUT
    ]).decode().strip())
    proc = subprocess.run([
        "ffmpeg", "-i", OUT, "-af", "silencedetect=noise=-32dB:d=0.18",
        "-f", "null", "-"
    ], capture_output=True, text=True)
    silences = [line.strip() for line in proc.stderr.splitlines() if "silence_" in line]
    print(f"rate={rate} -> duration={dur:.3f}s")
    for s in silences:
        print(" ", s)
    meta = {"voice": VOICE, "text": TEXT, "file": OUT, "duration": dur, "rate": rate, "silences": silences}
    with open("assets/audio/vo_v2_meta.json", "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)

asyncio.run(main())
