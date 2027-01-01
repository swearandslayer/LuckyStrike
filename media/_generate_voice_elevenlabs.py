# -*- coding: utf-8 -*-
"""STRIKE 英语配音生成（ElevenLabs 免费版 · 默认音色）

只生成英语部分（27 句），法语 8 句仍由 edge-tts 脚本生成。
用法：在 media/ 下运行  python3 _generate_voice_elevenlabs.py
"""
import json, os, urllib.request, urllib.error

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "voice")
os.makedirs(BASE, exist_ok=True)


def load_key():
    env = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")
    for line in open(env, encoding="utf-8"):
        if line.startswith("ELEVENLABS_API_KEY="):
            return line.strip().split("=", 1)[1]
    raise SystemExit("未找到 API key（media/.env）")


KEY = load_key()
MODEL = "eleven_multilingual_v2"

# 免费版默认音色（21 个预置音色内）
VOICES = {
    "francis": "cjVigY5qzO86Huf0OWal",   # Eric - Smooth, Trustworthy, classy（圆润优雅）
    "pedro":   "IKne3meq5aSn9XLyUdCD",   # Charlie - Deep, Confident, Energetic（年轻）
    "arthur":  "TX3LPaxmHKxFdv7VOQHJ",   # Liam - Energetic, Confident（年轻自信少年感）
    "gambler": "onwK4e9ZLuTAKqWW03F9",   # Daniel - Steady Broadcaster, british
    "owner":   "pFZP5JQG7iQjIQuC4Bku",   # Lily - Velvety Actress, british female
}

# 每角色语气（stability 越低越活泼/情绪化，越高越平稳）
STYLE = {
    "francis": {"stability": 0.55, "similarity_boost": 0.8},   # 圆润稳定
    "pedro":   {"stability": 0.45, "similarity_boost": 0.75},  # 温柔自然
    "arthur":  {"stability": 0.38, "similarity_boost": 0.75},  # 活泼快嘴
    "gambler": {"stability": 0.32, "similarity_boost": 0.7},   # 激动
    "owner":   {"stability": 0.5,  "similarity_boost": 0.75},
}

# (文件名, 角色, 台词) —— 仅英语部分
LINES = [
    ("pedro-01",   "pedro",   "I thought you'd invite me to your apartment. Isn't a hotel a little... direct?"),
    ("pedro-02",   "pedro",   "Never mind. I'm just so happy, Fran. I hope you... like what I brought."),
    ("francis-05", "francis", "Do you mean the custard tarts, or yourself?"),
    ("francis-06", "francis", "So, you're going home next week?"),
    ("pedro-03",   "pedro",   "Are you going to ask me to stay?"),
    ("francis-07", "francis", "Ah, actually, I was planning exactly that."),
    ("francis-08", "francis", "Pedro."),
    ("pedro-04",   "pedro",   "Hmm?"),
    ("francis-09", "francis", "I still prefer you as you are now."),
    ("pedro-05",   "pedro",   "What do you mean?"),
    ("francis-10", "francis", "Close your eyes."),
    ("pedro-06",   "pedro",   "What are you doing? You're making this so tense."),
    ("francis-11", "francis", "I can't bear to see you go."),
    ("francis-12", "francis", "Don't move."),
    ("francis-13", "francis", "Didn't you want to stay here?"),
    ("francis-14", "francis", "Don't be like this."),
    ("arthur-01",  "arthur",  "Fuck."),
    ("arthur-02",  "arthur",  "One hand. Minimum bet."),
    ("gambler-01", "gambler", "You fucking cheated!"),
    ("arthur-03",  "arthur",  "I just used my head."),
    ("gambler-02", "gambler", "Using your head is cheating!"),
    ("arthur-04",  "arthur",  "Hey. Got a light?"),
    ("arthur-05",  "arthur",  "Thanks."),
    ("arthur-06",  "arthur",  "Out this late, with blood on your coat — you've definitely got secrets to hide."),
    ("francis-15", "francis", "You know it's a secret."),
    ("arthur-07",  "arthur",  "Then take your secret and get lost."),
    ("owner-01",   "owner",   "Please enjoy your éclair soon. The cream will collapse."),
]


def tts(text, role, out):
    vid = VOICES[role]
    style = STYLE[role]
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{vid}"
    body = json.dumps({
        "text": text,
        "model_id": MODEL,
        "voice_settings": {
            "stability": style["stability"],
            "similarity_boost": style["similarity_boost"],
            "style": 0.0,
            "use_speaker_boost": True,
        },
    }).encode()
    req = urllib.request.Request(url, data=body, headers={
        "xi-api-key": KEY,
        "Content-Type": "application/json",
        "Accept": "audio/mpeg",
    })
    data = urllib.request.urlopen(req).read()
    with open(out, "wb") as f:
        f.write(data)


if __name__ == "__main__":
    for name, role, text in LINES:
        out = os.path.join(BASE, name + ".mp3")
        try:
            tts(text, role, out)
            print("OK  ", name, "|", role)
        except urllib.error.HTTPError as e:
            print("FAIL", name, e.code, e.read().decode()[:160])
    print("ALL_DONE", len(LINES))
