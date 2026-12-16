def solution(k, m, score):
    answer = 0
    # 점수 높은 순으로 정렬
    score.sort(reverse=True)
    
    box = []
    for idx, val in enumerate(score):
        box.append(val)
        if(len(box)==m):
            answer += min(box) * m
            box = []

    return answer