class Solution:
    def getEatingTime(self, rate:int, piles:List[int])->int:
        time = 0
        for pile in piles:
            time += math.ceil(pile/rate)
        return time


    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # in one hour min koko can eat 1 and max can be the max of the piles
        #  so k can be in range of 1 and 4
        # but we have to minimize this k such that all bananas are being eaten in only given h hours
        # for i in range(1,max(piles)+1):
        #     if self.getEatingTime(i,piles) <= h:
        #         return i
        
        # return -1

        l = 1
        r = max(piles)
        res = r
        while(l<=r):
            m = (l+r)//2
            if self.getEatingTime(m,piles)<=h:
                res = m
                r = m - 1
            else:
                l = m + 1
    
        return res
             
