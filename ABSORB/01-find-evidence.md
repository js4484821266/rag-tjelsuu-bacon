# 01 · 원문에서 답변의 근거 찾기

**약 10분** · [fiction.txt](../fiction.txt)를 Python으로 읽어 문장에 번호를 붙이고, 질문 한 개에 근거를 들어 답합니다.

RAG에서 검색 단계가 하는 일은 **답변에 필요한 근거 문장을 고르는 것**입니다. 이번에는 그 일을 직접 해 봅니다. 예를 들어 “철수는 몇 살인가요?”에는 “23살입니다. [S1]”이라고 답할 수 있습니다. `[S1]`을 보면 나이가 원문 어디에 적혀 있는지 바로 확인할 수 있습니다.

## 원문에 문장 번호 붙이기

저장소 루트에서 `python`을 실행해 아래 코드를 붙여 넣으세요. 마지막 `print` 줄 뒤에는 Enter를 한 번 더 누릅니다.

```python
import re
from pathlib import Path

text = Path("fiction.txt").read_text(encoding="utf-8").strip()
sentences = re.split(r"(?<=[.!?])\s+", text)

for number, sentence in enumerate(sentences, start=1):
    print(f"[S{number}] {sentence}")
```

`read_text`는 파일 내용을 문자열로 읽습니다. `re.split`은 이 소설에서 문장 끝 기호 뒤의 공백을 찾아 문자열을 나눕니다. `[S1]`부터 `[S5]`까지 다섯 줄이 나오면 준비 끝입니다.

## 실습 한 문제

**철수는 얼마나 자주, 어떤 취미를 즐기나요?**

한 문장으로 답하고 뒤에 근거 ID를 적으세요. 제출 전에 각 근거를 다시 읽고, **얼마나 자주**와 **무엇을 하는지**를 둘 다 확인할 수 있는지 살펴보세요.

[포트폴리오로 돌아가기](../README.md)
