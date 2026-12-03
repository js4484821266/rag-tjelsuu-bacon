import re
from pathlib import Path

text = Path("fiction.txt").read_text(encoding="utf-8").strip()
sentences = re.split(r"(?<=[.!?])\s+", text)

for number, sentence in enumerate(sentences, start=1):
    print(f"[S{number}] {sentence}")
