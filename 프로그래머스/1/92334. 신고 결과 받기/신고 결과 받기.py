def solution(id_list, report, k):
    answer = {name:0 for name in id_list} # 신고자 : 메일받은 횟수
    reporter = {name : [] for name in id_list} # 신고자 : [신고당한사람]
    ban = {name:0 for name in id_list} # 신고당한사람 : 신고당한 횟수
    
    report = set(report) # 같은 신고 중복 제거
    
    for i in report:
        a,b = i.split()
        reporter[a].append(b)
        ban[b] += 1
        
    # 정지 당할 사람
    banned = []
    for name in ban:
        if(ban.get(name) >= k):
            banned.append(name) 
    
    for name in id_list:
        for target in reporter[name]:
            if(target in banned):
                answer[name] += 1
    
    result = []
    for i in answer.values():
        result.append(i)
    
    return result