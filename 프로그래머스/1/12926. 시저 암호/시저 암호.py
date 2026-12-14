def solution(s, n):
    answer=''
    lower ='abcdefghijklmnopqrstuvwxyz'
    upper = lower.upper()
    k = 0
    for i in s:
        if(i in lower):
            k = lower.find(i)
            i = lower[(k+n)%26]
        elif(i in upper):
            k = upper.find(i)
            i = upper[(k+n)%26]
        answer += i
    return answer