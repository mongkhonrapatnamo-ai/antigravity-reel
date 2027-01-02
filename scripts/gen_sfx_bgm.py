import math
import struct
import wave
import os

SR = 44100
os.makedirs("assets/audio", exist_ok=True)

def save_wav(path, samples):
    with wave.open(path, "w") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        clamped = [max(-1.0, min(1.0, s)) for s in samples]
        data = struct.pack("<" + "h" * len(clamped), *[int(s * 32767) for s in clamped])
        w.writeframes(data)

# 1. Background music: playful dark-mystery Roblox synth loop (34s)
dur = 34.0
n = int(SR * dur)
bgm = [0.0] * n
bpm = 132
beat = 60.0 / bpm
# Minor key bouncy bass + plucky arpeggio
bass_notes = [110.0, 110.0, 130.81, 146.83, 110.0, 110.0, 98.0, 103.83] # A2, C3, D3, G2, G#2
arp_notes = [440.0, 523.25, 659.25, 587.33, 440.0, 493.88, 523.25, 392.0]

for i in range(n):
    t = i / SR
    b_idx = int(t / beat)
    b_pos = (t % beat) / beat
    # Bassline: slightly softer during Scene 4 (18.4-23.7) for suspense
    suspense = 18.4 <= t < 23.7
    end_drop = t >= 28.65
    val = 0.0
    if not end_drop:
        freq = bass_notes[b_idx % len(bass_notes)]
        env = math.exp(-b_pos * (5.0 if not suspense else 8.0))
        wave_b = 0.55 * math.sin(2 * math.pi * freq * t) + 0.25 * math.sin(4 * math.pi * freq * t)
        val += 0.22 * env * wave_b * (0.45 if suspense else 1.0)
        # Hi-hat tick on off-beats
        if not suspense:
            sub_idx = int(t / (beat / 2))
            sub_pos = (t % (beat / 2)) / (beat / 2)
            # simple deterministic pseudo-noise
            noise = math.sin(i * 12.9898) * 43758.5453
            noise = (noise - math.floor(noise)) * 2 - 1
            if sub_idx % 2 == 1:
                val += 0.045 * math.exp(-sub_pos * 28.0) * noise
            # Subtle punchy kick on every beat
            k_freq = 120.0 * math.exp(-b_pos * 18.0) + 42.0
            val += 0.16 * math.exp(-b_pos * 14.0) * math.sin(2 * math.pi * k_freq * t)
        # Plucky arp
        a_step = int(t / (beat / 2))
        a_pos = (t % (beat / 2)) / (beat / 2)
        af = arp_notes[a_step % len(arp_notes)]
        a_env = math.exp(-a_pos * 9.0)
        val += (0.04 if suspense else 0.07) * a_env * math.sin(2 * math.pi * af * t)
    else:
        # Dramatic dark drone during cliffhanger EP.2 reveal
        env_end = min(1.0, (t - 28.65) / 0.6) * max(0.0, 1.0 - max(0.0, t - 32.5) / 1.5)
        val += 0.18 * env_end * (math.sin(2 * math.pi * 55.0 * t) + 0.5 * math.sin(2 * math.pi * 82.41 * t))
    # Overall fade in / out
    fade = min(1.0, t / 0.4) * min(1.0, (dur - t) / 0.6)
    bgm[i] = val * fade

save_wav("assets/audio/bgm.wav", bgm)

# 2. SFX: impact boom (for hook zoom, box drop, door slam)
def make_boom(path, d=0.45, f0=140.0, f1=38.0, gain=0.75):
    samples = []
    for i in range(int(SR * d)):
        t = i / SR
        p = t / d
        freq = f0 * ((f1 / f0) ** (p ** 0.5))
        env = math.exp(-p * 6.5)
        noise = math.sin(i * 91.7) * 43758.5453
        noise = (noise - math.floor(noise)) * 2 - 1
        s = 0.8 * math.sin(2 * math.pi * freq * t) + 0.2 * noise * math.exp(-p * 14.0)
        samples.append(s * env * gain)
    save_wav(path, samples)

# 3. SFX: whoosh (for transitions & run)
def make_whoosh(path, d=0.35, gain=0.45):
    samples = []
    for i in range(int(SR * d)):
        t = i / SR
        p = t / d
        env = math.sin(math.pi * p) ** 1.6
        noise = math.sin(i * 45.3 + p * 800.0) * 43758.5453
        noise = (noise - math.floor(noise)) * 2 - 1
        tone = math.sin(2 * math.pi * (180 + 520 * p) * t)
        samples.append((0.65 * noise + 0.35 * tone) * env * gain)
    save_wav(path, samples)

# 4. SFX: comic pop / alert (for principal glare & ep2 card)
def make_alert(path, d=0.55, gain=0.5):
    samples = []
    for i in range(int(SR * d)):
        t = i / SR
        p = t / d
        freq = 580.0 if t < 0.14 else 310.0
        env = math.exp(-p * 4.5)
        s = 0.7 * math.sin(2 * math.pi * freq * t) + 0.3 * math.sin(4 * math.pi * freq * t)
        samples.append(s * env * gain)
    save_wav(path, samples)

# 5. SFX: dramatic cliffhanger sting (EP.2 title card)
def make_sting(path, d=1.6, gain=0.6):
    samples = []
    freqs = [110.0, 164.81, 220.0, 261.63]
    for i in range(int(SR * d)):
        t = i / SR
        p = t / d
        env = math.exp(-p * 2.2) * min(1.0, t / 0.02)
        s = sum(math.sin(2 * math.pi * f * t) for f in freqs) / len(freqs)
        samples.append(s * env * gain)
    save_wav(path, samples)

make_boom("assets/audio/sfx_boom.wav", 0.5, 160, 36, 0.7)
make_boom("assets/audio/sfx_thud.wav", 0.32, 190, 48, 0.6)
make_whoosh("assets/audio/sfx_whoosh.wav", 0.36, 0.42)
make_alert("assets/audio/sfx_alert.wav", 0.48, 0.45)
make_sting("assets/audio/sfx_sting.wav", 1.8, 0.55)
print("Generated BGM and SFX successfully.")
