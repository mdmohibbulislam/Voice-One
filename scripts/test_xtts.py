"""First test of the XTTS-v2 engine on CPU using a built-in voice."""
import os
import time
from pathlib import Path

# Keep downloaded models inside the project (on D:) instead of C:.
# This must be set BEFORE importing TTS.
BASE_DIR = Path(__file__).resolve().parent.parent
os.environ["TTS_HOME"] = str(BASE_DIR / "models")

import psutil
import soundfile as sf
import torch
from TTS.api import TTS

MODEL_NAME = "tts_models/multilingual/multi-dataset/xtts_v2"
OUTPUT_DIR = BASE_DIR / "scripts" / "output"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_FILE = OUTPUT_DIR / "test_en.wav"

TEXT = "Hello! This is a short test of my voice engine, running on the CPU."


def ram_used_gb():
    """RAM used by this Python process, in GB."""
    return psutil.Process(os.getpid()).memory_info().rss / (1024 ** 3)


def main():
    torch.set_num_threads(4)  # matches your 4 physical CPU cores
    print(f"Model folder: {BASE_DIR / 'models'}")
    print("Loading XTTS-v2 (the first run downloads about 2 GB)...")

    start = time.time()
    tts = TTS(MODEL_NAME).to("cpu")
    print(f"Model loaded in {time.time() - start:.1f} s | RAM used: {ram_used_gb():.2f} GB")

    print("Generating speech...")
    start = time.time()
    tts.tts_to_file(
        text=TEXT,
        speaker="Claribel Dervla",  # one of the model's built-in voices
        language="en",
        file_path=str(OUTPUT_FILE),
    )
    elapsed = time.time() - start

    info = sf.info(str(OUTPUT_FILE))
    print(f"Done. Saved: {OUTPUT_FILE}")
    print(f"Audio length: {info.duration:.1f} s | Generation time: {elapsed:.1f} s")
    print(f"Speed: {elapsed / info.duration:.1f}x slower than real time")
    print(f"Peak-ish RAM used: {ram_used_gb():.2f} GB")


if __name__ == "__main__":
    main()