class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        n,m=len(grid),len(grid[0])
        def valid(i,j,n,m):
            return False if i<0 or i>=n or j<0 or j>=m else True
        di=[-1,0,1,0]
        dj=[0,1,0,-1]
        def bfs(srci,srcj,vis,graph,n,m):
            q=[]
            q.append((srci,srcj))
            vis[srci][srcj]=True
            while q:
                i,j=q.pop(0)
                for k in range(4):
                    ni,nj=i+di[k],j+dj[k]
                    if valid(ni,nj,n,m):
                        if not vis[ni][nj] and graph[ni][nj]=="1":
                            vis[ni][nj]=True 
                            q.append((ni,nj))
        c=0
        vis=[[False]*m for _ in range(n)]
        for i in range(n):
            for j in range(m):
                if grid[i][j]=="1" and not vis[i][j]:
                    c+=1
                    bfs(i,j,vis,grid,n,m)
        return c
