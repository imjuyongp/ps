def solution(a, b, n):
    # 빈병 a병을 주면 콜라 b병을 준다. (빈병 n개)
    answer = 0 # 총 받는 콜라
    get = 0 # 한번 교환 시 받는 콜라
    
    while(n>=a):
        get = (n//a)*b
        n = n%a
        answer += get
        n += get
        get = 0
    return answer