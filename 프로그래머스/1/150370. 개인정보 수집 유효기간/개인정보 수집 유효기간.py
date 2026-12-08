def solution(today, terms, privacies):
    
    answer = []
    
    year = int(today[:4])
    month = int(today[5:7])
    day = int(today[8:])
    
    duration = {}
    
    for t in terms:
        typ, due = t.split()
        duration[typ] = int(due)
    
    for i in range(0, len(privacies)):
        date, typ = privacies[i].split()
        date_y = int(date[:4])
        date_m = int(date[5:7])
        date_d = int(date[8:])
        
        if date_m + duration[typ] > 12:
            total = date_m + duration[typ]
            date_y += (total - 1) // 12
            date_m = (total - 1) % 12 + 1
        else:
            date_m = date_m + duration[typ]
        
        if date_y < year:
            answer.append(i+1)
        elif date_y == year:
            if date_m < month:
                answer.append(i+1)
            elif date_m == month:
                if date_d <= day:
                    answer.append(i+1)
    
    return answer