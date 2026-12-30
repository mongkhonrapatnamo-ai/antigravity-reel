# ชุดทำรีลใน Antigravity (Windows)

## 1. ติดตั้ง (PowerShell)
    winget install OpenJS.NodeJS.LTS
    winget install Gyan.FFmpeg
    winget install Python.Python.3.12

ปิดแล้วเปิด PowerShell ใหม่ เช็กว่า `node -v` ได้ 22.19 ขึ้นไป แล้วรันในโฟลเดอร์นี้

    py -3.12 -m pip install edge-tts openai-whisper
    npx skills add heygen-com/hyperframes

ตอนมีตัวเลือกให้เลือก "Core Skills"

## 2. ใช้งาน
1. แตก zip แล้วเปิดโฟลเดอร์นี้ใน Antigravity
2. ใส่คลิปตัวอย่างที่ชอบ 2-3 คลิปใน refs/ (ดูเป็นแนวทางเท่านั้น)
3. เปิด PROMPT.txt แก้ [หัวข้อ] แล้ววางในแชต
4. อ่านสคริปต์ที่มันเสนอ ถ้าโอเคค่อยตอบ "อนุมัติ"
5. ไฟล์เสร็จอยู่ที่ out/reel.mp4

หมายเหตุ: ชุดนี้ยังไม่ได้ทดลองรันบนเครื่องจริง

