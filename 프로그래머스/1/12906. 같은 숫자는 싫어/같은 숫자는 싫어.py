def solution(arr):
    answer = []
    for idx, val in enumerate(arr):
        if(idx == 0):
            answer.append(val)
            continue
        if(arr[idx-1] == arr[idx]):
            continue
        answer.append(val)
    return answer