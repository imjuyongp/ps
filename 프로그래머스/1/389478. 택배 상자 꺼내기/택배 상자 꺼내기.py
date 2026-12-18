def solution(n, w, num):
    answer = 0
    
    # 층 반환 함수
    def row(k):
        t = (k-1) // w
        return t
    
    # 열 반환 함수
    def col(k):
        t = (k-1) % w
        if(row(k) % 2 == 1): # 홀수층
            t = w - 1 - t # 뒤집기
        return t
        
    for i in range(1,n+1):
        if(col(i) == col(num)):
            if(row(i)>=row(num)):
                answer += 1

    return answer