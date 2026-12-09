def solution(s):
    answer = ''
    result=[]
    s = s.split(" ")
    for i in s:
        for idx in range(0,len(i)):
            if(idx%2==0):
                answer+=i[idx].upper()
            else:
                answer+=i[idx].lower()
        result.append(answer)
        answer = ''
    return " ".join(result)