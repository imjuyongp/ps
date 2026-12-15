def solution(number, limit, power):
    answer = 0
    weapon = 0
    # 무기의 공격력(약수의 개수)을 구하는 함수
    def cnt_attack(k):
        cnt = 0
        i = 1
        while (i*i <= k):
            if(k%i==0):
                if(i*i==k):
                    cnt += 1
                else:
                    cnt += 2
            i += 1
        return cnt
    
    # 기사단원들 순회
    for i in range(1, number+1):
        weapon = cnt_attack(i) # 구매할 무기의 공격력
        if(weapon > limit):
            weapon = power
        answer += weapon
        
    return answer