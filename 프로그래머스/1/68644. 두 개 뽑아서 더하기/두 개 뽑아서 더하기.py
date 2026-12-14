def solution(numbers):
    answer = []
    k = 0
    for i in range(0,len(numbers)):
        for j in range(i+1,len(numbers)):
            k = numbers[i] + numbers[j]
            answer.append(k)
    return sorted(set(answer))