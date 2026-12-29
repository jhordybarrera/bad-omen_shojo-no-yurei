# Lyrics: Bad Omen - Shojo no Yurei


## Separar vocal
```bash
sudo apt update
sudo apt install ffmpeg python3-venv

python3 -m venv .venv
source .venv/bin/activate

pip install numpy

pip install demucs
```


```bash
demucs --two-stems=vocals "Shojo no Yurei - Bad Omen.mp3"
```

## Transcribir al japonés

```bash
# pip install -U openai-whisper
pip install -U faster-whisper
```

```bash
# whisper 'separated/htdemucs/Shojo no Yurei - Bad Omen/vocals.wav' \
#   --model large-v3 \
#   --language Japanese \
#   --task transcribe \
#   --output_format all

OPENBLAS_NUM_THREADS=1 \
OMP_NUM_THREADS=$(nproc) \
python -u transcribe.py
```