# 03 · 앞 문장을 함께 가져오기

**약 10분** · [02단원](./02-keyword-search.md)에서 `베이컨`을 검색하니 취미는 알 수 있었지만 빈도는 빠졌습니다. 이번에는 검색에 걸린 문장과 그 바로 앞 문장을 함께 가져옵니다.

## 검색 결과에 앞 문장 추가하기

01단원에서 `sentences`를 만든 Python 창에 아래 코드를 붙여 넣으세요. 검색어와 일치한 문장 ID를 먼저 출력하고, 이어 답변에 참고할 문장들을 원문 순서대로 출력합니다.

```python
keyword = "베이컨"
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
```

`set()`은 같은 문장 번호가 여러 번 추가돼도 한 번만 저장합니다. `index > 0`은 첫 문장에서 앞 문장을 찾다가 Python의 `sentences[-1]`로 마지막 문장을 가져오는 일을 막습니다.

이 방법으로 `[S3]` 앞에 있던 `[S2]`를 함께 읽을 수 있습니다. **검색에 직접 걸린 문장**과 **답변에 참고할 문장**을 따로 보면, 어떤 근거가 검색어로 발견됐고 어떤 근거가 앞 문장에서 보완됐는지 알 수 있습니다.

## 실습 한 문제

**검색어를 `비밀기지`로 바꾸면, 직접 검색된 ID와 최종적으로 출력된 문장 ID는 각각 무엇인가요?**

두 목록을 구분해서 적어 보세요.

[포트폴리오로 돌아가기](../README.md)
