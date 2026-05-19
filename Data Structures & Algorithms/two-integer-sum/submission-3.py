class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        visited={}
        idx=0
        while idx < len(nums):
            if target-nums[idx] in visited:
                a=idx
                return sorted([a,visited[target-nums[idx]]])
            else:
                visited[nums[idx]]=idx
                idx += 1
        return []