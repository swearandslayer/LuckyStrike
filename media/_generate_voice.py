# -*- coding: utf-8 -*-
"""STRIKE 法语配音生成（edge-tts · 微软神经语音）

只负责法语部分（弗朗西斯 ↔ 舅舅 电话 8 句）。
英语部分由 _generate_voice_elevenlabs.py 生成，互不覆盖。
用法：在 media/ 下运行  python3 _generate_voice.py
"""
import asyncio, os
import edge_tts

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "voice")
os.makedirs(BASE, exist_ok=True)

VOICE_STYLE = {
    "fr-FR-YvesNeural":    ("-6%", "-2Hz"),   # 弗朗西斯 年轻优雅
    "fr-FR-HenriNeural":   ("-8%", "-5Hz"),   # 舅舅 低沉权威
}

# (文件名, 音色, 法语台词)
LINES = [
    ("nbono-01",   "fr-FR-HenriNeural",   "D'autres familles ont repéré notre fonds aux Pays-Bas. Notre part est déjà tombée à quarante-sept pour cent."),
    ("francis-01", "fr-FR-YvesNeural",    "Je mène l'acquisition. La famille peut être tranquille."),
    ("nbono-02",   "fr-FR-HenriNeural",   "Tout va trop bien pour toi, Francis. La famille ne doute pas de toi, on te rappelle juste."),
    ("francis-02", "fr-FR-YvesNeural",    "Je m'en souviens. Comment va ma mère ?"),
    ("nbono-03",   "fr-FR-HenriNeural",   "Elle va bien. Elle ne dit presque plus rien, mais tes nouvelles lui font plaisir."),
    ("francis-03", "fr-FR-YvesNeural",    "Je ne l'ai jamais déçue."),
    ("nbono-04",   "fr-FR-HenriNeural",   "D'abord, ne nous déçois pas."),
    ("francis-04", "fr-FR-YvesNeural",    "C'est le but de ma vie. Je suis reconnaissant envers la famille."),
]


async def main():
    for name, voice, text in LINES:
        out = os.path.join(BASE, name + ".mp3")
        rate, pitch = VOICE_STYLE[voice]
        c = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch)
        await c.save(out)
        print("OK", name)


asyncio.run(main())
print("ALL_DONE", len(LINES))
