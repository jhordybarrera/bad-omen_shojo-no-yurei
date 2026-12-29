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
pip install -U openai-whisper
```

