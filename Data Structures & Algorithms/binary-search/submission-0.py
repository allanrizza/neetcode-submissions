class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if not nums:
            return -1
        vet = len(nums) // 2

        if nums[vet] == target:
            return vet
        
        if nums[vet] > target:
            res = self.search(nums[:vet], target)
            return res
        else:
            res = self.search(nums[vet+1:], target)
            return res if res == -1 else vet + 1 + res