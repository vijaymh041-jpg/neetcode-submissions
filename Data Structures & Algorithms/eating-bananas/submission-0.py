class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        cost = 0
        read = 0
        loop = True
        while loop == True:
            read += 1
            for i in range(len(piles)):
                if piles[i] > read:
                    cost += math.ceil(piles[i] / read)
                else:
                    cost += 1
            if cost <= h:
                loop = False
            cost = 0
        return read
