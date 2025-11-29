
# The Srt Subtitle Transcriptor

Simple Python script that converts `.srt` subtitle files into a plain-text transcript with time markers every N seconds.

Example use:  
Create a clean transcript of a movie or lecture with `[HH:MM:SS]` reference points so you can follow along in the video.

## Features
- Lists all `.srt` files in the current directory
- Simple terminal flow: pick file → pick interval
- Removes all original SRT timestamps and indices
- Merges subtitle text into a readable transcript
- Inserts reference markers like:
  - `[00:00:00]`, `[00:00:30]`, `[00:01:00]`, ...
- Outputs a `.txt` transcript file in the same folder as the source `.srt`

## Requirements
- Python 3.7+
- No external packages (standard library only)

## Installation
Clone/download the repo and make sure you have Python installed.  
No extra `pip install` is required.

## Usage
Run in a folder with your `.srt` files:

```bash
python srt-transcript.py
````

Then:

1. Choose the `.srt` file from the list
2. Enter the reference interval in seconds (e.g. `30`)

A transcript file will appear in the same folder (with a `.txt` extension), containing something like:

```text
[00:00:00]

First lines of dialogue.

[00:00:30]

Next part of the conversation...
```

## Optional: Build .exe

```bash
pip install pyinstaller
pyinstaller --onefile srt-transcript.py
```

The executable will be in `dist/`.
Put your `.srt` files next to it and run.

```
::contentReference[oaicite:0]{index=0}
```
