# V.O.I.N.E.

**Voice Operating Intelligent Narrative Engine**: a personal, local voice cloning and text-to-speech project built on [Coqui XTTS-v2](https://github.com/idiap/coqui-ai-TTS), running entirely on your own computer.

## Status

Early development. The project currently consists of standalone Python scripts that generate speech and clone a voice from a reference recording. The Django web interface is planned but not built yet.

## What works today

- Text-to-speech with a built-in XTTS-v2 voice (`scripts/test_xtts.py`)
- Voice cloning from your own reference recording (`scripts/clone_xtts.py`)
- Speed control for cloned speech
- CPU-only inference (no GPU required)

## Planned

- Django web app with Bootstrap 5
- Upload recordings and manage voice profiles
- Text-to-speech from saved profiles, with playback and download
- Generation history
- More languages, including Bangla (Bengali). Support has not been verified yet.

## Requirements

- Windows 11 (developed and tested here)
- Python 3.11 (tested with 3.11.9)
- [FFmpeg](https://ffmpeg.org/) available on your PATH
- About 2 GB of free disk space for the XTTS-v2 model, and about 2 GB of free RAM while generating

## Setup

Run these in PowerShell from the project folder.

1. Create and activate a virtual environment:

   ```powershell
   py -3.11 -m venv venv
   venv\Scripts\Activate
   ```

2. Install the CPU build of PyTorch first:

   ```powershell
   pip install torch==2.8.0 torchaudio==2.8.0 --index-url https://download.pytorch.org/whl/cpu
   ```

3. Install the remaining dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

4. Accept the XTTS-v2 license terms for the current terminal session (see the license note below):

   ```powershell
   $env:COQUI_TOS_AGREED = "1"
   ```

## Usage

Test speech with the built-in voice. The first run downloads the model (about 1.9 GB) into the `models` folder:

```powershell
python scripts\test_xtts.py
```

Clone your own voice. Put your reference recording at `scripts\samples\my_voice.wav` (a clean 10-second clip works well), then run:

```powershell
python scripts\clone_xtts.py
```

The generated audio is saved in `scripts\output`.

## Performance notes

Measured on an Intel Core i5-1035G1 with 7.8 GB RAM and no GPU:

- Loading the model takes roughly 1 to 2 minutes.
- Generating speech takes about 5 times longer than the audio it produces.
- Memory use is about 1.6 to 1.9 GB.

## Known issues

- `transformers` must stay below version 5 (tested with 4.57.6) because version 5.x crashed generation.

## Project structure

```text
V.O.I.N.E/
├── scripts/
│   ├── test_xtts.py     # built-in voice speech test
│   ├── clone_xtts.py    # voice cloning from a reference recording
│   ├── samples/         # your reference recordings (not tracked by Git)
│   └── output/          # generated audio (not tracked by Git)
├── models/              # downloaded XTTS-v2 model (not tracked by Git)
├── requirements.txt
└── README.md
```

## Responsible use

Only clone your own voice or a voice you have explicit permission to use. Voice samples and generated audio are excluded from the repository on purpose, so personal recordings are never uploaded.
