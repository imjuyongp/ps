def solution(n):
    answer = 0
    sam = ""
    while(n>0):
        sam += str(n % 3)
        n = n // 3
    for i in sam:
        answer = answer * 3 + int(i)
    return answer