class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort()
        st=[]
        end=[]
        for i in intervals:
            st.append(i[0])
            end.append(i[1])
        s=st[0]
        e=end[0]
        ans=[]
        n=len(intervals)
        for i in range(1,n):
            if st[i]<=e:
                e=max(e,end[i])
            else:
                ans.append([s,e])
                s=st[i]
                e=end[i]
        ans.append([s,e])
        return ans