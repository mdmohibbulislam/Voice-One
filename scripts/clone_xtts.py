"""Clone a voice from a reference WAV and speak text with XTTS-v2 (CPU)."""
import argparse
import os
import sys
import time
from pathlib import Path

# Keep downloaded models inside the project (on D:). Set BEFORE importing TTS.
BASE_DIR = Path(__file__).resolve().parent.parent
os.environ["TTS_HOME"] = str(BASE_DIR / "models")

import psutil
import soundfile as sf
import torch
from TTS.api import TTS

MODEL_NAME = "tts_models/multilingual/multi-dataset/xtts_v2"

# Languages supported by XTTS-v2.
SUPPORTED_LANGUAGES = [
    "en", "es", "fr", "de", "it", "pt", "pl", "tr", "ru",
    "nl", "cs", "ar", "zh-cn", "ja", "hu", "ko", "hi",
]


def parse_args():
    parser = argparse.ArgumentParser(description="Voice cloning test with XTTS-v2")
    parser.add_argument("--reference", required=True, help="Path to the reference WAV file")
    parser.add_argument("--text", required=True, help="Text to speak")
    parser.add_argument("--language", default="en", choices=SUPPORTED_LANGUAGES)
    parser.add_argument("--speed", type=float, default=1.0, help="Speech speed, 0.5 to 2.0")
    parser.add_argument(
        "--output",
        default=str(BASE_DIR / "scripts" / "output" / "clone_test.wav"),
        help="Where to save the generated WAV file",
    )
    return parser.parse_args()


def ram_used_gb():
    """RAM used by this Python process, in GB."""
    return psutil.Process(os.getpid()).memory_info().rss / (1024 ** 3)


def main():
    args = parse_args()

    reference = Path(args.reference)
    if not reference.is_file():
        sys.exit(f"Reference file not found: {reference}")
    if not 0.5 <= args.speed <= 2.0:
        sys.exit("--speed must be between 0.5 and 2.0")

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)

    torch.set_num_threads(4)  # matches your 4 physical CPU cores

    print("Loading XTTS-v2...")
    start = time.time()
    tts = TTS(MODEL_NAME).to("cpu")
    print(f"Model loaded in {time.time() - start:.1f} s")

    print(f"Cloning voice from: {reference}")
    print(f"Language: {args.language} | Speed: {args.speed}")
    start = time.time()
    tts.tts_to_file(
        text=args.text,
        speaker_wav=str(reference),
        language=args.language,
        speed=args.speed,
        file_path=str(output),
    )
    elapsed = time.time() - start

    info = sf.info(str(output))
    print(f"Done. Saved: {output}")
    print(f"Audio length: {info.duration:.1f} s | Generation time: {elapsed:.1f} s")
    print(f"RAM used: {ram_used_gb():.2f} GB")


if __name__ == "__main__":
    main()