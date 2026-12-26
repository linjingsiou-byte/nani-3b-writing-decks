"""
一鍵續跑升級腳本：當 Google AI Studio 免費層每日配額（10 RPD / 模型）重置後，
或升級為 Pay-as-you-go 後，執行本腳本即可自動讀取 audio/gemini_pending_manifest.json，
將單元 2～4 暫以台灣神經語音代打的 MP3 無縫替換為 Gemini 3.8 Flash TTS（Puck & Zephyr），
無須修改任何 HTML 網頁程式碼！
"""
import json
import subprocess
import time
import wave
from pathlib import Path
from google import genai
from google.genai import types

ws = Path(__file__).resolve().parent.parent
manifest_path = ws / "audio" / "gemini_pending_manifest.json"
key = (Path.home() / ".gemini_api_key").read_text(encoding="utf-8").strip()
client = genai.Client(api_key=key, http_options={"api_version": "v1beta"})

STYLE_PUCK = "warm, upbeat Taiwanese elementary school male teacher, natural Taiwanese Mandarin accent (zh-TW) without retroflex r-coloring, clear and engaging"
STYLE_ZEPHYR = "warm, bright Taiwanese elementary school female teacher, natural Taiwanese Mandarin accent (zh-TW) without retroflex r-coloring, clear expressive storytelling"
MODELS = ["gemini-3.8-flash-tts", "gemini-3.8-flash-lite-tts", "gemini-3.1-flash-tts-preview"]

def main():
    if not manifest_path.exists():
        print("所有音檔皆已完成 Gemini TTS 升級！")
        return
    pending = json.loads(manifest_path.read_text(encoding="utf-8"))
    print(f"準備升級剩餘 {len(pending)} 支音檔為 Gemini TTS (Puck & Zephyr)...")
    still_pending = []
    idx = 0
    for item in pending:
        mp3_p = ws / item["path"]
        wav_p = mp3_p.with_suffix(".wav")
        model = MODELS[idx % len(MODELS)]
        idx += 1
        style = STYLE_PUCK if item["voice"] == "Puck" else STYLE_ZEPHYR
        txt = item["text"] + (" <short pause>" if "3.8" in model else "")
        part = types.Part(text=txt, speech_metadata=types.SpeechMetadata(style=style)) if "3.8" in model else types.Part.from_text(text=item["text"])
        try:
            resp = client.models.generate_content(
                model=model,
                contents=[types.Content(role="user", parts=[part])],
                config=types.GenerateContentConfig(
                    response_modalities=["AUDIO"],
                    speech_config=types.SpeechConfig(
                        voice_config=types.VoiceConfig(
                            prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name=item["voice"])
                        )
                    ),
                ),
            )
            data = resp.candidates[0].content.parts[0].inline_data.data
            if data[:4] == b"RIFF":
                wav_p.write_bytes(data)
            else:
                with wave.open(str(wav_p), "wb") as wf:
                    wf.setnchannels(1)
                    wf.setsampwidth(2)
                    wf.setframerate(24000)
                    wf.writeframes(data)
            subprocess.run(["ffmpeg", "-y", "-i", str(wav_p), "-codec:a", "libmp3lame", "-qscale:a", "4", str(mp3_p)], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            wav_p.unlink(missing_ok=True)
            print("Upgraded:", item["path"])
            time.sleep(8.0)
        except Exception as e:
            print("Quota paused at:", item["path"], str(e)[:100])
            still_pending.append(item)
            still_pending.extend(pending[pending.index(item)+1:])
            break

    manifest_path.write_text(json.dumps(still_pending, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"本次升級完成！尚餘 {len(still_pending)} 支待下次配額重置後續跑。")

if __name__ == "__main__":
    main()
