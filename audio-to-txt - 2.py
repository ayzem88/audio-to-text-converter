# audio_to_txt_ffmpeg.py
import os, json, tempfile, subprocess, shutil
from pathlib import Path
from openai import OpenAI

# ===== إعدادات =====
# API_KEY = "YOUR_API_KEY_HERE"  # ← اكتب مفتاحك هنا
API_KEY = os.getenv("OPENAI_API_KEY")  # أو استخدم متغير البيئة
AUDIO_DIR = Path("/Users/aymannji/Documents/الخوارزميات/تطبيقات وأدوات جاهزة/تحويل الصوت إلى نص/المقطع الصوتي")

CHUNK_MS  = 5 * 60 * 1000                   # 5 دقائق
BITRATE   = "192k"
MODEL     = "whisper-1"
LANG      = "ar"

EXTS = {".m4a", ".mp3", ".wav", ".mp4", ".mkv", ".aac", ".flac", ".ogg"}

# ===== توابع مساعدة =====
def ensure_tools():
    for bin_ in ("ffmpeg", "ffprobe"):
        if not shutil.which(bin_):
            raise RuntimeError(f"{bin_} غير موجود في PATH.")

def format_time(ms: int) -> str:
    s, ms = divmod(ms, 1000)
    m, s = divmod(s, 60)
    h, m = divmod(m, 60)
    return f"{h:02d}:{m:02d}:{s:02d}"

def probe_duration_ms(path: Path) -> int:
    r = subprocess.run(
        ["ffprobe","-v","error","-show_entries","format=duration",
         "-of","json",str(path)],
        capture_output=True, text=True, check=True
    )
    return int(float(json.loads(r.stdout)["format"]["duration"]) * 1000)

def export_chunk_ffmpeg(in_path: Path, start_ms: int, length_ms: int) -> Path:
    start_s  = start_ms / 1000
    length_s = length_ms / 1000
    out_path = Path(tempfile.mkstemp(suffix=".mp3")[1])
    cmd = [
        "ffmpeg","-y","-loglevel","error",
        "-ss", f"{start_s:.3f}","-t", f"{length_s:.3f}",
        "-i", str(in_path),
        "-b:a", BITRATE, str(out_path)
    ]
    subprocess.run(cmd, check=True)
    return out_path

def split_into_chunks(in_path: Path, chunk_ms: int):
    dur_ms = probe_duration_ms(in_path)
    chunks = []
    for start in range(0, dur_ms, chunk_ms):
        length = min(chunk_ms, dur_ms - start)
        out = export_chunk_ffmpeg(in_path, start, length)
        chunks.append((out, start))
    return chunks

def transcribe_file(client: OpenAI, file_path: Path) -> str:
    with open(file_path, "rb") as f:
        resp = client.audio.transcriptions.create(
            model=MODEL, file=f, language=LANG
        )
    return resp.text if hasattr(resp,"text") else resp["text"]

# ===== التنفيذ =====
def main():
    ensure_tools()
    client = OpenAI(api_key=API_KEY)

    if not AUDIO_DIR.exists():
        raise FileNotFoundError(f"المجلد غير موجود: {AUDIO_DIR}")

    for p in sorted(AUDIO_DIR.iterdir()):
        if not p.is_file() or p.suffix.lower() not in EXTS:
            continue

        print(f"معالجة الملف: {p.name}")
        chunks = split_into_chunks(p, CHUNK_MS)

        lines = []
        for i,(chunk_path,start_ms) in enumerate(chunks,1):
            ts = format_time(start_ms)
            print(f"  جزء {i}/{len(chunks)} من {ts}")
            try:
                text = transcribe_file(client, chunk_path)
                lines.append(f"From {ts} - {text}")
            finally:
                chunk_path.unlink(missing_ok=True)

        out_txt = p.with_suffix(".txt")
        out_txt.write_text("\n".join(lines), encoding="utf-8")
        print(f"تم الحفظ: {out_txt}")

if __name__ == "__main__":
    main()
