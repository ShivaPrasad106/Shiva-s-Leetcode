class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        t=0
        st=0

        for i in range(len(gas)):
            x=gas[i]-cost[i]
            t+=x
            if (t<0):
                st=i+1
                t=0
        return st if sum(gas)>=sum(cost) else -1