def solution(friends, gifts):
    answer = 0
    get = 0 # 선물 받은 횟수
    give = 0 # 선물 준 횟수
    dic = { a : { b : 0 for b in friends } for a in friends } # a가 b에게 준 횟수
    score = {a : 0 for a in friends} # 선물 지수
    
    for i in gifts:
        a,b = i.split()
        dic[a][b] += 1
    
    # 선물 지수 계산
    for i in gifts:
        a,b = i.split()
        score[a] += 1 # a는 준 사람이기 때문에 선물지수 +1
        score[b] -= 1 # b는 받은 사람이기 때문에 선물지수 -1
        
    result = []
    # 각 사람의 다음달에 받을 선물 개수 계산
    for i in friends:
        answer = 0
        for j in friends:
            if(i == j): continue
            if(dic[i][j] > dic[j][i]):
                answer += 1
            if(dic[i][j] == dic[j][i] and score[i] > score[j]):
                answer += 1
        result.append(answer)
    
    return max(result)