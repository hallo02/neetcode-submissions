class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l = 1;
        r = len(numbers)
        while True:
            sum = numbers[l-1] + numbers[r-1]
            if sum == target: return [l,r]
            elif sum < target:
                l=l+1
            else: 
                r=r-1
        