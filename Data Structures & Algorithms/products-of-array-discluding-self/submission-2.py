class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = 1
        num_zeroes = 0
        zero_ind = -1
        for ind, num in enumerate(nums):
            if not num:
                if num_zeroes == 1:
                    return [0]*len(nums)
                num_zeroes += 1
                zero_ind = ind
            else:
                product *= num
        res = []
        if num_zeroes:
            res = [0]*len(nums)
            res[zero_ind] = product
        else:
            for num in nums:
                res.append(int(product/num))
        return res
        
        

