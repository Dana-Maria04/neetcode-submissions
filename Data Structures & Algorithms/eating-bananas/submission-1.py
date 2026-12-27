class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # binary search on the value of the K, not ont he array piles
        # binary search in the bounds 1 to max(piles), if we set the lower bound left = min(piles)
        # we might lose the minimum k (for example for piles = [10] and h = 10  we can eat 1 banana per h)
        left = 1
        right = max(piles)
        ans = max(piles) # we know that the maximul from the piles works

        while left <= right:
            mid = (right + left) // 2
            h_cnt = 0
            for banana in piles:
                h_cnt += math.ceil(banana / mid) # compute how long it takes to eat with the current k = mid

            print(left)
            print(right)
            print(mid)
            print("iteration: ", h_cnt)
            print("\n")

            if h_cnt <= h:
                ans = min(ans, mid)
                right = mid - 1
            else: # koko is eating to slow -> we need a smaller h_cnt -> therefore we need a bigger mid
                left = mid + 1
        return ans

