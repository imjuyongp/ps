def solution(babbling):
    answer = 0
    speak = ["aya", "ye", "woo", "ma"]
    
    # 발음 가능한 단어를 지운 후 다 지워지면 발음 가능
    for i in babbling:
        if any(j * 2 in i for j in speak):
            continue
        for j in speak:
            i = i.replace(j," ") # 공백으로 변경
        if(i.isspace()):
            answer += 1
        
    return answer