def solution(a, b):
    answer = ''
    weeks = ['FRI','SAT','SUN','MON','TUE','WED','THU']
    month = [31,29,31,30,31,30,31,31,30,31,30,31]
    days = 0
    
    days = sum(month[0:a-1],b)
    answer = weeks[days % 7 - 1]   
    return answer