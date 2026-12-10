import sys
sys.setrecursionlimit(20000)

class Solution:
    def numSquares(self, n: int) -> int:
        nums = [i*i for i in range(1,n+1) if i*i <= n]
        nums = sorted(nums, key = lambda x: -x)
        ln = len(nums)
        memo = dict()
        def recurse(i, running_s):
            nonlocal n, nums
            if running_s == n:
                return 0
            if i >= ln:
                return float('inf')
            if (i, running_s) in memo:
                return memo[(i, running_s)]
            if running_s > n:
                memo[(i, running_s)] = float('inf')
                return memo[(i, running_s)]

            
            # print(running_s)
            case = recurse(i+1, running_s)
            if (nums[i] + running_s) <= n:
                memo[(i, running_s)] = min(1 + recurse(i, nums[i] + running_s), case)
                return memo[(i, running_s)]

            memo[(i, running_s)] = case
            return case

        return recurse(0,0)
        