import re
from pathlib import Path

text = Path("fiction.txt").read_text(encoding="utf-8").strip()
sentences = re.split(r"(?<=[.!?])\s+", text)

for number, sentence in enumerate(sentences, start=1):
    print(f"[S{number}] {sentence}")

keyword = "비밀기지"
matches = []
context_indices = set()

for index, sentence in enumerate(sentences):
    if keyword in sentence:
        matches.append(index)
        context_indices.add(index)
        if index > 0:
            context_indices.add(index - 1)

print("검색된 ID", [f"S{i + 1}" for i in matches])
for i in sorted(context_indices):
    print(f"[S{i + 1}] {sentences[i]}")
