#!/usr/bin/env python3
"""tts: one narration clip per line with the Gemini API (key injected by the environment proxy).

Usage: python3 yadam/tts.py PROJECT_DIR [--model gemini-3.8-flash-tts] [--voice Charon]
Reads PROJECT_DIR/lines.json  {"ko": {"p1": [...], "p2": [...]}, "en": {...}}
Writes PROJECT_DIR/vo/{lang}_{part}_{NN}.wav (24 kHz mono); existing files are skipped.

Models: gemini-3.8-flash-tts (default) and gemini-3.8-flash-lite-tts take the line only:
they read any style prompt aloud and refuse system instructions, and they return a full WAV.
The older gemini-2.5-flash-preview-tts takes a style prompt and returns raw PCM; it is retired
on Vertex on 2027-06-15 (AI Studio has its own schedule), so it is kept only as a fallback.
"""
import argparse, base64, json, os, time, urllib.request, wave

OLD_STYLE = {"ko": "차분하고 따뜻한 옛날이야기 이야기꾼 목소리로, 보통 속도로 읽어 주세요. 따옴표 안 대사는 인물처럼 살짝 감정을 넣어 주세요:\n",
             "en": "Read as a warm, calm folktale storyteller at a natural pace; give quoted lines a little character emotion:\n"}

def speak(text, model, voice):
    body = {"contents": [{"parts": [{"text": text}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    for attempt in range(4):
        try:
            r = json.load(urllib.request.urlopen(urllib.request.Request(url, data=json.dumps(body).encode(),
                    headers={"Content-Type": "application/json", "x-goog-api-key": "proxy-injected"}), timeout=180))
            if r.get("candidates") and r["candidates"][0].get("content"):
                return base64.b64decode(r["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
            print("no audio, retry", json.dumps(r)[:200])
        except Exception as e:
            print("retry", e)
        time.sleep(5 * (attempt + 1))
    raise SystemExit(f"TTS failed: {text[:40]}")

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("project")
    ap.add_argument("--model", default="gemini-3.8-flash-tts"); ap.add_argument("--voice", default="Charon")
    a = ap.parse_args()
    lines = json.load(open(os.path.join(a.project, "lines.json"), encoding="utf-8"))
    os.makedirs(os.path.join(a.project, "vo"), exist_ok=True)
    old = "2.5" in a.model
    for lang, parts in lines.items():
        for part, ls in parts.items():
            for i, t in enumerate(ls, 1):
                out = os.path.join(a.project, "vo", f"{lang}_{part}_{i:02d}.wav")
                if os.path.exists(out):
                    continue
                data = speak((OLD_STYLE[lang] + t) if old else t, a.model, a.voice)
                if data[:4] == b"RIFF":
                    open(out, "wb").write(data)
                else:
                    w = wave.open(out, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(data); w.close()
                print(lang, part, i, flush=True)

if __name__ == "__main__":
    main()
