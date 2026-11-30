class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        n = len(nums)
        res = [1] * n
        pre = 1                  # product of everything left of i so far
        suf = 1                  # product of everything right of j so far
        for i in range(n):
            j = n - 1 - i
            res[i] *= pre        # give position i its left part
            pre *= nums[i]
            res[j] *= suf        # give position j its right part
            suf *= nums[j]
        return res
        
