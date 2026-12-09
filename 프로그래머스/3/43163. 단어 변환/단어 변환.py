from collections import deque

def solution(begin, target, words):
    if target not in words:
        return 0

    q = deque([(begin, 0)])          # (현재 단어, 지금까지 단계 수)
    visited = set([begin])

    while q:
        word, step = q.popleft()
        if word == target:
            return step
        for w in words:
            if w not in visited and diff_one(word, w):
                visited.add(w)
                q.append((w, step + 1))
    return 0

def diff_one(a, b):
    cnt = 0
    for x, y in zip(a, b):
        if x != y:
            cnt += 1
    return cnt == 1    