def solution(sizes):
    answer = 0
    
    w,h = [],[]
    for i in sizes:
        w.append(max(i))
        h.append(min(i))
        
    return max(w) * max(h)