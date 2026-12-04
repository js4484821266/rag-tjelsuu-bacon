import re
from pathlib import Path

text = Path("fiction.txt").read_text(encoding="utf-8").strip()
sentences = re.split(r"(?<=[.!?])\s+", text)

for number, sentence in enumerate(sentences, start=1):
    print(f"[S{number}] {sentence}")
keywords = ["베이컨", "대접"]
top_k = 1
hits = []

for number, sentence in enumerate(sentences, start=1):
    score = sum(word in sentence for word in keywords)
    if score > 0:
        hits.append((number, score))

hits.sort(key=lambda hit: hit[1], reverse=True)
for number, score in hits[:top_k]:
    print(f"[S{number}] {score}점")
