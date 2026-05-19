class Solution:
    def search(self, nums: List[int], target: int) -> int:

        left=0
        right=len(nums)-1
        
        while(left <= right):
            idx=(left+right)//2
            candidate = nums[idx]
            print(left,idx,right)
            if candidate == target: return idx
            elif candidate < target:
                left=idx+1
                right=right
            else:
                left=left
                right=idx-1
        return -1


    