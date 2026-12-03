Stable Audio 3 Small-SFX — Object Scale & Physical Properties Evaluation

This repository contains the generation script, prompt logs, and audio outputs for an evaluation of Stable Audio 3 Small-SFX (`stabilityai/stable-audio-3-small-sfx`) focused on generating sound effects that communicate object size, weight, and physical properties for game sound design.

Repository Structure
stable-audio-sfx-project/
├── src/
│   └── generate_sound.py   # Text-to-audio generation script
├── outputs/                # Generated raw .wav clips (and processed examples)
├── prompts/                # Logged text prompts corresponding to generated files
├── stable-audio-3/         # Cloned Stable Audio 3 model repository
└── README.md               # Project overview and usage instructions

(Note: Local virtual environment files `.venv/` and downloaded Hugging Face model weights are excluded from the archive to keep file size manageable.)

Requirements & Setup

Python: Python 3.10
Package Manager: `uv`
Hardware Used: NVIDIA GeForce RTX 5050 Laptop GPU (8 GB VRAM) for local inference
Dependencies: `torch`, `torchaudio`, `soundfile`, `stable-audio-3`

Installation Steps

1. Create and activate a Python 3.10 virtual environment:
   python -m venv .venv
   Windows PowerShell:
   .venv\Scripts\Activate.ps1

2. Install dependencies using `uv`:
   uv pip install torch torchaudio soundfile
   uv pip install -e ./stable-audio-3

3. Authenticate with Hugging Face:
   Log in locally to Hugging Face (`huggingface-cli login`) and accept the model license for `stabilityai/stable-audio-3-small-sfx`.
   Model weights will download and cache locally on the first run.

Usage
1. Open `src/generate_sound.py`.
2. Set the `prompt` string to describe the target sound effect (including scale, material, and movement).
3. Keep `duration=5` (for consistent 5-second evaluation clips) and specify the output `.wav` file path inside `outputs/`.
4. Run the script from your activated virtual environment:
   python src/generate_sound.py
5. Log the prompt alongside the output filename so generated clips can be traced back to their exact text descriptions.

Post-Processing Notes

All formal evaluation scores in the accompanying report were conducted on raw, unprocessed `.wav` outputs. Selected clips were subsequently imported into Pro Toolsfor lightweight post-processing (trimming silence, adding fades, gain matching, and light EQ) to demonstrate integration into a practical sound design workflow.