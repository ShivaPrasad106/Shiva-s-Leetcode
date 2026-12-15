class Solution:
    def countPairs(self, n: int, edges: list[list[int]]) -> int:
        def bfs(src,graph,vis,ans,n):
            c=0
            q=[src]
            vis[src]=1
            while q:
                x=q.pop(0)
                c+=1
                for i in graph[x]:
                    if vis[i]==0:
                        vis[i]=1
                        q.append(i)
            ans.append(c)
        l=[[] for _ in range(n)]
        for i in edges:
            x,y=i[0],i[1]
            l[x].append(y)
            l[y].append(x)
        ans=[]
        vis=[0]*(n)
        for i in range(n):
            if vis[i]==0:
                bfs(i,l,vis,ans,n)
        res=0
        for i in ans:
            res+=i*(n-i)
            n-=i
        return res