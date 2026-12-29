import json
from pathlib import Path
from faster_whisper import WhisperModel

AUDIO = Path(
    "separated/htdemucs/"
    "Shojo no Yurei - Bad Omen/vocals.wav"
)

OUTPUT = Path("transcripciones")
OUTPUT.mkdir(exist_ok=True)

model = WhisperModel(
    "large-v3",
    device="cpu",
    compute_type="int8",
    cpu_threads=4,
    num_workers=1
)

segments, info = model.transcribe(
    str(AUDIO),
    language="ja",
    task="transcribe",
    beam_size=5,
    vad_filter=False,
    condition_on_previous_text=False
)

results = []

for segment in segments:
    item = {
        "start": segment.start,
        "end": segment.end,
        "text": segment.text.strip()
    }

    results.append(item)

    print(
        f"[{segment.start:.2f} --> "
        f"{segment.end:.2f}] "
        f"{segment.text}",
        flush=True
    )

with open(
    OUTPUT / "japanese.json",
    "w",
    encoding="utf-8"
) as file:
    json.dump(
        results,
        file,
        ensure_ascii=False,
        indent=2
    )

with open(
    OUTPUT / "japanese.txt",
    "w",
    encoding="utf-8"
) as file:
    for segment in results:
        file.write(segment["text"] + "\n")

def timestamp(seconds):
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    milliseconds = round((seconds % 1) * 1000)

    return (
        f"{hours:02}:"
        f"{minutes:02}:"
        f"{secs:02},"
        f"{milliseconds:03}"
    )

with open(
    OUTPUT / "japanese.srt",
    "w",
    encoding="utf-8"
) as file:
    for index, segment in enumerate(results, 1):
        file.write(
            f"{index}\n"
            f"{timestamp(segment['start'])} --> "
            f"{timestamp(segment['end'])}\n"
            f"{segment['text']}\n\n"
        )

print("\nTranscripción finalizada.")