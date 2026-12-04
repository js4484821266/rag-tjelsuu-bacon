# 06 · 키워드로 검색 순위 매기기

**약 10분** · [02단원](./02-keyword-search.md)에서는 키워드 하나에 걸린 문장을 모두 출력했습니다. 이번에는 문장마다 일치한 키워드 수를 점수로 매겨 상위 결과를 고릅니다.

## 점수로 상위 문장 고르기

[01단원](./01-find-evidence.md)에서 `sentences`를 만든 Python 창에서 실행하세요.

```python
# 검색할 단어와 가져올 문장의 최대 개수를 정한다.
keywords = ["베이컨", "비밀기지"]
top_k = 2
# 정렬 후에도 원문을 찾을 수 있도록 (문장 번호, 점수) 쌍을 모은다.
hits = []

for number, sentence in enumerate(sentences, start=1):
    # 포함 여부가 True면 1점이다. 같은 단어가 문장에 여러 번 나와도 한 번만 센다.
    score = sum(word in sentence for word in keywords)
    # 일치한 단어가 있는 문장만 후보에 넣어, 0점 문장이 결과에 섞이지 않게 한다.
    if score > 0:
        hits.append((number, score))

# hit[1]인 점수를 내림차순으로 정렬한다. 동점은 원문에 먼저 나온 문장이 앞선다.
hits.sort(key=lambda hit: hit[1], reverse=True)
# 후보가 top_k개보다 적으면 있는 결과까지만 출력한다.
for number, score in hits[:top_k]:
    print(f"[S{number}] {score}점")
```

`word in sentence`가 `True`일 때마다 `sum`이 1점을 더합니다. `hit[1]`은 `(문장 번호, 점수)`의 두 번째 값이므로 점수가 큰 결과부터 정렬됩니다. 동점 결과는 원문 순서를 유지합니다.

예제에서는 두 단어가 모두 들어 있는 `[S3]`, `[S4]`가 각각 2점으로 출력됩니다. `hits[:top_k]`는 정렬된 결과의 앞에서부터 최대 `k`개를 고릅니다. 이 방식을 **Top-k**라고 합니다. 점수가 0인 문장은 후보에 넣지 않습니다.

## 실습 한 문제

**`keywords = ["베이컨", "대접"]`, `top_k = 1`로 바꾸면 어느 문장이 몇 점으로 출력되나요?**

실행 전에 예상해 보고, 결과를 `문장 ID, 점수` 형식으로 적어 보세요.

[포트폴리오로 돌아가기](../README.md)
