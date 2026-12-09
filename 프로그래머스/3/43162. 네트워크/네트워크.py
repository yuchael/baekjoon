def solution(n, computers):
    
    visited = [False] * n
    
    def dfs(i):
        visited[i] = True
        
        for j in range(n):
            if not visited[j] and computers[i][j] == 1:
                dfs(j)
        
    answer = 0
    
    for i in range(n):
        if not visited[i]:
            dfs(i)
            answer += 1
    
    return answer